"""Spaced repetition over wiki/concepts/: each concept page is a card, scheduled with SM-2."""
import datetime
import pathlib

import config
import db

WIKI = pathlib.Path(config.WIKI_ROOT).resolve()
CONCEPTS = WIKI / "concepts"


def resolve_page(ref: str) -> pathlib.Path | None:
    """'imutabilidade', 'concepts/imutabilidade' or 'wiki/concepts/imutabilidade.md' -> file inside wiki/, else None."""
    ref = ref.strip().removeprefix("wiki/").removesuffix(".md")
    candidates = [WIKI / f"{ref}.md"] if "/" in ref else [CONCEPTS / f"{ref}.md", WIKI / f"{ref}.md"]
    for path in candidates:
        path = path.resolve()
        # is_relative_to blocks '../' escapes: tool input comes from an LLM, not from us
        if path.is_relative_to(WIKI) and path.is_file():
            return path
    return None


def sm2(reps: int, interval: float, ease: float, grade: int) -> tuple[int, float, float]:
    """SM-2: grade 0-5 (>=3 = recalled). Returns the new (reps, interval_days, ease)."""
    if grade < 3:
        reps, interval = 0, 1
    else:
        interval = 1 if reps == 0 else 6 if reps == 1 else round(interval * ease)
        reps += 1
    ease = max(1.3, ease + 0.1 - (5 - grade) * (0.08 + (5 - grade) * 0.02))
    return reps, interval, ease


def record_review(concept: str, grade: int, today: datetime.date | None = None) -> dict:
    path = resolve_page(concept)
    if path is None or path.parent != CONCEPTS:
        raise ValueError(f"conceito não encontrado em wiki/concepts/: {concept}")
    if not 0 <= grade <= 5:
        raise ValueError("grade deve estar entre 0 e 5")

    slug = path.stem
    today = today or datetime.date.today()
    c = db.get_conn()
    row = c.execute("select reps, interval_days, ease from reviews where concept = ?", [slug]).fetchone()
    reps, interval, ease = sm2(*(row or (0, 0, 2.5)), grade)
    due = (today + datetime.timedelta(days=interval)).isoformat()
    with c:
        c.execute(
            """
            insert into reviews (concept, due, interval_days, ease, reps, last_grade, last_reviewed)
            values (?, ?, ?, ?, ?, ?, ?)
            on conflict(concept) do update set
                due = excluded.due, interval_days = excluded.interval_days, ease = excluded.ease,
                reps = excluded.reps, last_grade = excluded.last_grade, last_reviewed = excluded.last_reviewed
            """,
            [slug, due, interval, ease, reps, grade, today.isoformat()],
        )
    return {"concept": slug, "due": due, "interval_days": interval, "ease": round(ease, 2), "reps": reps}


def next_reviews(limit: int = 5, today: datetime.date | None = None) -> dict:
    today = (today or datetime.date.today()).isoformat()
    c = db.get_conn()
    due = [
        {"concept": r[0], "due": r[1], "last_grade": r[2]}
        for r in c.execute(
            "select concept, due, last_grade from reviews where due <= ? order by due, ease", [today]
        )
        # a concept page renamed or deleted since it was studied is skipped, not served
        if (CONCEPTS / f"{r[0]}.md").is_file()
    ]
    total, upcoming = c.execute("select count(*), min(due) from reviews where due > ?", [today]).fetchone()
    return {"due": due[:limit], "due_count": len(due), "deck_size": len(due) + total, "next_due": upcoming}
