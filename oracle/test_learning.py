"""Self-check for the Learning Engine, no network: python test_learning.py"""
import datetime
import os
import pathlib
import tempfile

tmp = pathlib.Path(tempfile.mkdtemp())
os.environ.update(OPENAI_API_KEY="x", ORACLE_API_KEY="x", DB_PATH=str(tmp / "test.db"))

import db  # noqa: E402
import learning  # noqa: E402

wiki = tmp / "wiki"
(wiki / "concepts").mkdir(parents=True)
(wiki / "entities").mkdir()
(wiki / "concepts" / "imutabilidade.md").write_text("# Imutabilidade")
(wiki / "concepts" / "closure.md").write_text("# Closure")
(wiki / "entities" / "fernando-daciuk.md").write_text("# Fernando")
(tmp / "secret.md").write_text("fora da wiki")
raw = tmp / "raw"
raw.mkdir()
(raw / "transcricao.md").write_text("# Transcrição")
(raw / "livro.epub").write_text("x")
(raw / "notas.txt").write_text("extensão não ingerida")
learning.WIKI, learning.RAW, learning.CONCEPTS = wiki.resolve(), raw.resolve(), (wiki / "concepts").resolve()

# SM-2: 1 -> 6 -> interval*ease days while recalled; a miss resets to 1 day and lowers ease
assert learning.sm2(0, 0, 2.5, 5) == (1, 1, 2.6)
r, i, e = learning.sm2(1, 1, 2.6, 5)
assert (r, i) == (2, 6)
assert learning.sm2(2, 6, e, 5)[:2] == (3, 16)
r, i, e = learning.sm2(3, 16, 2.8, 1)
assert (r, i) == (0, 1) and abs(e - 2.26) < 1e-9
assert learning.sm2(0, 1, 1.3, 0)[2] == 1.3  # ease floor

# page resolution: every accepted spelling, nothing outside wiki/
for ref in ["imutabilidade", "concepts/imutabilidade", "wiki/concepts/imutabilidade.md"]:
    assert learning.resolve_page(ref) == learning.CONCEPTS / "imutabilidade.md", ref
assert learning.resolve_page("entities/fernando-daciuk").name == "fernando-daciuk.md"
assert learning.resolve_page("../secret") is None
assert learning.resolve_page("concepts/../../secret") is None
assert learning.resolve_page("nao-existe") is None
# raw/ sources, as search_wiki returns them, with or without .md; still no escapes or other extensions
assert learning.resolve_page("raw/transcricao.md").name == "transcricao.md"
assert learning.resolve_page("raw/transcricao").name == "transcricao.md"
assert learning.resolve_page("raw/livro.epub").name == "livro.epub"
assert learning.resolve_page("raw/notas.txt") is None
assert learning.resolve_page("raw/../secret") is None
assert learning.resolve_page("raw/../wiki/concepts/closure") is None  # raw/ refs stay inside raw/

day0 = datetime.date(2026, 12, 1)
for bad in [("fernando-daciuk", 4), ("nao-existe", 4), ("imutabilidade", 6), ("raw/transcricao", 4)]:
    try:
        learning.record_review(*bad, today=day0)
        raise AssertionError(f"should reject {bad}")
    except ValueError:
        pass

assert learning.record_review("imutabilidade", 5, today=day0)["due"] == "2026-12-02"
assert learning.record_review("wiki/concepts/closure.md", 2, today=day0)["due"] == "2026-12-02"

assert learning.next_reviews(today=day0)["due"] == []  # nothing due on the day studied
nxt = learning.next_reviews(today=day0 + datetime.timedelta(days=1))
assert [d["concept"] for d in nxt["due"]] == ["closure", "imutabilidade"]  # same day: lower ease first
assert nxt["deck_size"] == 2

# recalled again next day -> 6 days out
assert learning.record_review("imutabilidade", 5, today=datetime.date(2026, 12, 2))["due"] == "2026-12-08"

# a second call the same day (retry / repeated tool call) changes nothing and is not logged
again = learning.record_review("imutabilidade", 1, today=datetime.date(2026, 12, 2))
assert again["already_reviewed_today"] and again["due"] == "2026-12-08" and again["grade_kept"] == 5, again

log = db.get_conn().execute("select concept, grade, reviewed_on, due from review_log order by id").fetchall()
assert log == [
    ("imutabilidade", 5, "2026-12-01", "2026-12-02"),
    ("closure", 2, "2026-12-01", "2026-12-02"),
    ("imutabilidade", 5, "2026-12-02", "2026-12-08"),
], log

(wiki / "concepts" / "closure.md").unlink()  # page deleted -> not served for review
assert learning.next_reviews(today=datetime.date(2026, 12, 3))["due"] == []

print("ok")
