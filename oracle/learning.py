"""Spaced repetition over wiki/concepts/: each concept page is a card, scheduled with SM-2."""
import datetime
import pathlib

import config
import db

WIKI = pathlib.Path(config.WIKI_ROOT).resolve()
RAW = pathlib.Path(config.RAW_ROOT).resolve()
CONCEPTS = WIKI / "concepts"


def resolve_page(ref: str) -> pathlib.Path | None:
    """Any source search_wiki returns ('wiki/...', 'raw/...pdf') or a wiki shorthand
    ('imutabilidade', 'concepts/imutabilidade') -> the file, or None if it is not inside wiki/ or raw/."""
    ref = ref.strip()
    top, _, rest = ref.partition("/")
    base, rel = (WIKI if top == "wiki" else RAW, rest) if top in ("wiki", "raw") and rest else (WIKI, ref)
    names = [rel] if pathlib.PurePath(rel).suffix in config.INGESTIBLE_EXTENSIONS else [f"{rel}.md"]
    dirs = [CONCEPTS, WIKI] if base == WIKI and "/" not in rel else [base]
    for d in dirs:
        for name in names:
            path = (d / name).resolve()
            # is_relative_to blocks '../' and symlink escapes: tool input comes from an LLM, not from us
            if path.is_relative_to(base) and path.suffix in config.INGESTIBLE_EXTENSIONS and path.is_file():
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
    row = c.execute(
        "select reps, interval_days, ease, due, last_grade, last_reviewed from reviews where concept = ?", [slug]
    ).fetchone()
    if row and row[5] == today.isoformat():
        # SM-2 counts the first review of the day. A second call (client retry, model repeating the
        # tool call, re-test after seeing the answer) must not push the interval forward again.
        return {
            "concept": slug, "due": row[3], "interval_days": row[1], "ease": round(row[2], 2), "reps": row[0],
            "already_reviewed_today": True, "grade_kept": row[4],
        }
    reps, interval, ease = sm2(*(row[:3] if row else (0, 0, 2.5)), grade)
    due = (today + datetime.timedelta(days=interval)).isoformat()
    with c:
        c.execute(
            "insert into review_log (concept, grade, reviewed_on, interval_days, ease, due) values (?, ?, ?, ?, ?, ?)",
            [slug, grade, today.isoformat(), interval, ease, due],
        )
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
