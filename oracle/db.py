import os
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
        _conn.executescript(SCHEMA)
    return _conn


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


def match_documents(embedding: list[float], match_count: int = 5) -> list[dict]:
    # ponytail: brute-force scan (~ms for ~20k chunks); switch to a vec0 virtual table past ~200k chunks
    rows = get_conn().execute(
        """
        select source, content, 1 - vec_distance_cosine(embedding, ?) as similarity
        from documents
        order by similarity desc
        limit ?
        """,
        [sqlite_vec.serialize_float32(embedding), match_count],
    ).fetchall()
    return [{"source": r[0], "content": r[1], "similarity": r[2]} for r in rows]
