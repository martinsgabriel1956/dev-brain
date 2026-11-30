"""Self-check for incremental ingest + search, no network: python test_ingest.py"""
import os
import pathlib
import sys
import tempfile

tmp = pathlib.Path(tempfile.mkdtemp())
os.environ.update(OPENAI_API_KEY="x", ORACLE_API_KEY="x", DB_PATH=str(tmp / "test.db"))

import config  # noqa: E402
import db  # noqa: E402
import ingest  # noqa: E402

WORDS = ["alpha", "beta", "gamma"]


def fake_embed(texts):
    # one-hot on the first known word, so search results are predictable
    return [[1.0 if w in t else 0.0 for w in WORDS] + [0.001] * (config.EMBEDDING_DIMENSIONS - 3) for t in texts]


ingest.embed_batch = fake_embed
wiki = tmp / "wiki"
wiki.mkdir()
config.WIKI_ROOT = str(wiki)
config.RAW_ROOT = str(tmp / "raw-not-there")


def run():
    sys.argv = ["ingest.py"]
    ingest.main()


(wiki / "a.md").write_text("alpha page, conteúdo de teste")
(wiki / "b.md").write_text("beta page, conteúdo de teste")
(wiki / "index.md").write_text("gamma — excluded")
run()
assert db.source_hash("wiki/a.md") and db.source_hash("wiki/b.md")
assert db.source_hash("wiki/index.md") is None

hit = db.search(fake_embed(["beta"])[0], "beta", 1)[0]
assert hit["source"] == "wiki/b.md" and hit["match"] == "vetor + palavra-chave", hit

assert ingest.ingest_file(wiki / "a.md", "wiki/a.md") is None  # unchanged -> skipped

(wiki / "a.md").write_text("gamma page, conteúdo de teste")  # changed -> re-embedded
(wiki / "b.md").unlink()  # deleted -> pruned
run()
assert db.search(fake_embed(["gamma"])[0], "gamma", 1)[0]["source"] == "wiki/a.md"
assert db.source_hash("wiki/b.md") is None
assert db.get_conn().execute("select count(*) from documents").fetchone()[0] == 1

# keyword search finds an exact term the (useless here) vector misses; FTS stays in sync on delete
(wiki / "c.md").write_text("---\ntitle: \"Arrays\"\naliases: [\"vetores\"]\n---\n# Arrays\n\n## Métodos\n\nO splice muta o array.\n\n## Key Sources\n\n- [[wiki/sources/x]]\n")
run()
hit = db.search(fake_embed(["nada"])[0], "como funciona o splice?", 1)[0]
assert hit["source"] == "wiki/c.md" and "palavra-chave" in hit["match"], hit
assert hit["content"].startswith("Arrays (vetores) > Métodos\n\n"), hit["content"]  # heading context
assert db.search(fake_embed(["nada"])[0], "Spliçe", 1)[0]["source"] == "wiki/c.md"  # accents/case folded
assert not any("wiki/sources/x" in r["content"] for r in db.search(fake_embed(["nada"])[0], "sources", 10))
(wiki / "c.md").unlink()
run()
assert db.get_conn().execute("select count(*) from documents_fts where documents_fts match 'splice'").fetchone()[0] == 0

# changing the embedding model re-embeds every file once; an unchanged model re-embeds nothing
calls = []
real_ingest_file = ingest.ingest_file
ingest.ingest_file = lambda path, source: calls.append(real_ingest_file(path, source)) or calls[-1]
run()
assert calls == [None], calls  # wiki/a.md unchanged, model unchanged
config.EMBEDDING_MODEL, calls[:] = "outro-modelo", []
run()
assert calls == [1], calls  # wiped and re-embedded
assert db.get_conn().execute("select value from meta where key = 'embedding_model'").fetchone()[0] == "outro-modelo"

# race with a concurrent ingest: ids ranked, then another process replaces those chunks and commits,
# then the rows are fetched. Inside one read snapshot the lookup still sees what was ranked.
import sqlite3  # noqa: E402

def ingest_replaces(ids):
    other = sqlite3.connect(os.environ["DB_PATH"])  # a second process, like the cron ingest
    other.execute(f"delete from documents where id in ({','.join('?' * len(ids))})", ids)
    other.commit()
    other.close()

ids = db.rank_keyword("gamma")
assert ids
try:
    ingest_replaces(ids)
    db.sources_of(ids)
    raise AssertionError("without a snapshot the lookup should miss the deleted ids")
except KeyError:
    pass

run()  # re-ingest: wiki/a.md is unchanged by hash, so restore its rows by forcing a new model
config.EMBEDDING_MODEL = "terceiro-modelo"
run()
with db.read_snapshot():
    ids = db.rank_keyword("gamma")
    ingest_replaces(ids)
    assert db.sources_of(ids) == ["wiki/a.md"] * len(ids)
assert db.rank_keyword("gamma") == []  # after the snapshot, the delete is visible

# search is wiki-only by default; raw/ transcripts only when asked (prefix "")
raw = tmp / "raw"
raw.mkdir()
(raw / "transcricao.md").write_text("transcrição falando de outbox outbox outbox, bem repetitiva")
(wiki / "outbox.md").write_text("# Outbox\n\nO outbox grava o evento na mesma transação do banco.")
config.RAW_ROOT = str(raw)
run()
nothing = fake_embed(["nada"])[0]
assert {r["source"] for r in db.search(nothing, "outbox", 5)} == {"wiki/outbox.md"}
assert {r["source"] for r in db.search(nothing, "outbox", 5, prefix="")} == {"wiki/outbox.md", "raw/transcricao.md"}
assert db.sources_of(db.rank_vector(nothing, 50, "raw/")) == ["raw/transcricao.md"]

# one result per page: a long page matching in every section must not take all k slots
(wiki / "longa.md").write_text("# Longa\n" + "".join(f"\n## Seção {i}\n\nkappa kappa kappa, parte {i} do texto.\n" for i in range(4)))
(wiki / "curta.md").write_text("# Curta\n\nmenciona kappa uma vez só, de passagem.")
run()
fused = db.fuse(db.rank_vector(nothing, 50, "wiki/"), db.rank_keyword("kappa", 50, "wiki/"))
assert db.sources_of(fused[:2]) == ["wiki/longa.md", "wiki/longa.md"]  # the problem: chunk-level top 2
assert [r["source"] for r in db.search(nothing, "kappa", 2)] == ["wiki/longa.md", "wiki/curta.md"]

print("ok")
