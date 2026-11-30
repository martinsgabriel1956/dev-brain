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


(wiki / "a.md").write_text("alpha page")
(wiki / "b.md").write_text("beta page")
(wiki / "index.md").write_text("gamma — excluded")
run()
assert db.source_hash("wiki/a.md") and db.source_hash("wiki/b.md")
assert db.source_hash("wiki/index.md") is None

hit = db.match_documents(fake_embed(["beta"])[0], 1)[0]
assert hit["source"] == "wiki/b.md" and hit["similarity"] > 0.9, hit

assert ingest.ingest_file(wiki / "a.md", "wiki/a.md") is None  # unchanged -> skipped

(wiki / "a.md").write_text("gamma page")  # changed -> re-embedded
(wiki / "b.md").unlink()  # deleted -> pruned
run()
assert db.match_documents(fake_embed(["gamma"])[0], 1)[0]["source"] == "wiki/a.md"
assert db.source_hash("wiki/b.md") is None
assert db.get_conn().execute("select count(*) from documents").fetchone()[0] == 1

print("ok")
