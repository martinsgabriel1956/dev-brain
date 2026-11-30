import contextlib
import os
import re
import sqlite3

import sqlite_vec

import config

SCHEMA = """
create table if not exists documents (
    id integer primary key,
    source text not null,
    content text not null,
    embedding blob not null  -- float32[EMBEDDING_DIMENSIONS], via sqlite_vec.serialize_float32
);
create index if not exists documents_source_idx on documents (source);

-- keyword index over the same chunks (external content: text is stored once, in documents).
-- Triggers keep it in sync, so replace_source/prune need no FTS code of their own.
create virtual table if not exists documents_fts using fts5(
    content, content='documents', content_rowid='id', tokenize='unicode61 remove_diacritics 2'
);
create trigger if not exists documents_fts_insert after insert on documents begin
    insert into documents_fts(rowid, content) values (new.id, new.content);
end;
create trigger if not exists documents_fts_delete after delete on documents begin
    insert into documents_fts(documents_fts, rowid, content) values ('delete', old.id, old.content);
end;

-- one row per ingested file; lets ingest skip unchanged files and prune deleted ones
create table if not exists sources (
    source text primary key,
    sha256 text not null
);

-- Learning Engine: one SM-2 card per wiki/concepts/<concept>.md. NOT derived from the repo:
-- unlike documents/sources, this is the only table a re-ingest cannot rebuild, so back it up.
create table if not exists reviews (
    concept text primary key,
    due text not null,               -- ISO date of the next review
    interval_days real not null,
    ease real not null,
    reps integer not null,
    last_grade integer not null,
    last_reviewed text not null
);
create index if not exists reviews_due_idx on reviews (due);

-- append-only: one row per counted review (reviews only keeps the current schedule).
-- Same backup rule as reviews. Feeds progress views and a future switch to FSRS.
create table if not exists review_log (
    id integer primary key,
    concept text not null,
    grade integer not null,
    reviewed_on text not null,       -- ISO date, in the server's local time zone (TZ)
    interval_days real not null,     -- schedule that resulted from this review
    ease real not null,
    due text not null,
    logged_at text not null default (datetime('now'))  -- UTC
);
create index if not exists review_log_concept_idx on review_log (concept, reviewed_on);
-- reviews recorded before review_log existed: keep their last result as the first history row
insert into review_log (concept, grade, reviewed_on, interval_days, ease, due)
    select concept, last_grade, last_reviewed, interval_days, ease, due from reviews
    where concept not in (select concept from review_log);

-- embedding model the stored vectors came from (see ingest.check_embedding_model)
create table if not exists meta (key text primary key, value text not null);
"""

_conn: sqlite3.Connection | None = None


def get_conn() -> sqlite3.Connection:
    global _conn
    if _conn is None:
        os.makedirs(os.path.dirname(os.path.abspath(config.DB_PATH)), exist_ok=True)
        _conn = sqlite3.connect(config.DB_PATH, check_same_thread=False)
        _conn.enable_load_extension(True)
        sqlite_vec.load(_conn)
        _conn.enable_load_extension(False)
        # WAL: the server keeps reading while the ingest cron writes
        _conn.execute("pragma journal_mode=wal")
        has_fts = _conn.execute("select 1 from sqlite_master where name = 'documents_fts'").fetchone()
        _conn.executescript(SCHEMA)
        if not has_fts:
            # DB created before FTS existed: index the chunks already there, or the delete
            # trigger would later try to remove rows the index never had
            _conn.execute("insert into documents_fts(documents_fts) values ('rebuild')")
            _conn.commit()
    return _conn


def ensure_embedding_model(model: str) -> bool:
    """Vectors from different models are not comparable (and may differ in size). If the configured
    model changed, drop every chunk so the ingest re-embeds all files. Returns True when it wiped.
    A DB without a record (created before this check) is assumed to match the current model."""
    c = get_conn()
    row = c.execute("select value from meta where key = 'embedding_model'").fetchone()
    if row and row[0] == model:
        return False
    with c:
        if row:
            c.execute("delete from documents")  # FTS follows via trigger
            c.execute("delete from sources")
        c.execute(
            "insert into meta (key, value) values ('embedding_model', ?) "
            "on conflict(key) do update set value = excluded.value",
            [model],
        )
    return bool(row)


def source_hash(source: str) -> str | None:
    row = get_conn().execute("select sha256 from sources where source = ?", [source]).fetchone()
    return row[0] if row else None


def replace_source(source: str, sha256: str, chunks: list[str], embeddings: list[list[float]]) -> None:
    """Swap all chunks of a source atomically: a search never sees it half-ingested."""
    with get_conn() as c:
        c.execute("delete from documents where source = ?", [source])
        c.executemany(
            "insert into documents (source, content, embedding) values (?, ?, ?)",
            [(source, ch, sqlite_vec.serialize_float32(e)) for ch, e in zip(chunks, embeddings)],
        )
        c.execute(
            "insert into sources (source, sha256) values (?, ?) "
            "on conflict(source) do update set sha256 = excluded.sha256",
            [source, sha256],
        )


def prune(prefix: str, keep: set[str]) -> list[str]:
    """Delete sources under `prefix` (e.g. 'wiki/') whose file no longer exists."""
    c = get_conn()
    known = [r[0] for r in c.execute("select source from sources where source like ? || '%'", [prefix])]
    gone = [s for s in known if s not in keep]
    with c:
        for s in gone:
            c.execute("delete from documents where source = ?", [s])
            c.execute("delete from sources where source = ?", [s])
    return gone


def _fts_query(text: str) -> str | None:
    """Natural-language query -> FTS5 OR of quoted terms (quoting neutralizes FTS syntax like AND/NEAR/*)."""
    terms = [t for t in re.findall(r"\w+", text) if len(t) > 1][:20]
    return " OR ".join(f'"{t}"' for t in terms) or None


@contextlib.contextmanager
def read_snapshot():
    """Run several reads against one consistent view of the DB. Search ranks ids and then fetches
    their rows in separate statements; without a shared snapshot, an ingest committing in between
    (replacing a file's chunks) leaves ranked ids that no longer exist. WAL keeps the snapshot
    readable while the writer goes on."""
    c = get_conn()
    c.execute("begin")
    try:
        yield c
    finally:
        c.execute("rollback")  # read-only: nothing to keep


def rank_vector(embedding: list[float], pool: int = 50, prefix: str = "") -> list[int]:
    """Chunk ids, closest embedding first, among sources starting with `prefix` ('' = all)."""
    # ponytail: brute-force vector scan (~90 ms at ~23k chunks, measured); vec0 virtual table past ~200k
    return [
        r[0] for r in get_conn().execute(
            "select id from documents where source like ? || '%' order by vec_distance_cosine(embedding, ?) limit ?",
            [prefix, sqlite_vec.serialize_float32(embedding), pool],
        )
    ]


def rank_keyword(query: str, pool: int = 50, prefix: str = "") -> list[int]:
    """Chunk ids, best BM25 first, among sources starting with `prefix` ('' = all)."""
    fts = _fts_query(query)
    return [
        r[0] for r in get_conn().execute(
            """
            select documents_fts.rowid from documents_fts join documents on documents.id = documents_fts.rowid
            where documents_fts match ? and documents.source like ? || '%'
            order by documents_fts.rank limit ?
            """,
            [fts, prefix, pool],
        )
    ] if fts else []


def fuse(*rankings: list[int]) -> list[int]:
    """Reciprocal Rank Fusion (k=60): rewards ids ranked high in any list, more so in several."""
    score: dict[int, float] = {}
    for ranking in rankings:
        for position, doc_id in enumerate(ranking):
            score[doc_id] = score.get(doc_id, 0.0) + 1 / (60 + position + 1)
    return sorted(score, key=score.get, reverse=True)


def sources_of(ids: list[int]) -> list[str]:
    """Source path of each chunk id, same order."""
    if not ids:
        return []
    rows = dict(get_conn().execute(
        f"select id, source from documents where id in ({','.join('?' * len(ids))})", ids
    ).fetchall())
    return [rows[i] for i in ids]


def distinct_pages(ids: list[int], k: int) -> list[int]:
    """First k ids from k different pages, in ranking order. A long page matching well would
    otherwise fill several of the k slots; the client can get_page for the rest of it."""
    seen: set[str] = set()
    out: list[int] = []
    for doc_id, source in zip(ids, sources_of(ids)):
        if source not in seen:
            seen.add(source)
            out.append(doc_id)
            if len(out) == k:
                break
    return out


# raw/ transcripts duplicate their wiki/sources/ summaries and, being longer and more repetitive,
# crowded the wiki out of the top results. Measured with eval_search.py: hit@5 88% -> 96% wiki-only.
WIKI_ONLY = "wiki/"


def search(embedding: list[float], query: str, k: int = 5, pool: int = 50, prefix: str = WIKI_ONLY) -> list[dict]:
    """Hybrid search: vector ranking + BM25 keyword ranking, fused with Reciprocal Rank Fusion.
    Vectors catch paraphrases; keywords catch exact terms (splice, vector_top_k) embeddings blur.
    Only wiki/ by default; prefix='' searches raw/ transcripts too."""
    with read_snapshot() as c:
        by_vector, by_keyword = rank_vector(embedding, pool, prefix), rank_keyword(query, pool, prefix)
        top = distinct_pages(fuse(by_vector, by_keyword), k)
        rows = {
            r[0]: r for r in c.execute(
                f"select id, source, content from documents where id in ({','.join('?' * len(top))})", top
            )
        } if top else {}
    vec, kw = set(by_vector), set(by_keyword)
    return [
        {
            "source": rows[i][1],
            "content": rows[i][2],
            "match": "vetor + palavra-chave" if i in vec and i in kw else "vetor" if i in vec else "palavra-chave",
        }
        for i in top
    ]
