"""Measures search quality on eval_questions.jsonl against the real brain.db.

    python eval_search.py            # hit@1, hit@k and MRR per mode; k defaults to search_wiki's top_k
    python eval_search.py -k 5

A question "hits" when one of its expected pages is among the top k results. Results are distinct
pages (best chunk of each), as search_wiki hands them to the client. Read-only on the DB; embeds the questions in one OpenAI call.
"""
import argparse
import json
import pathlib
import sys

import config
import db

HERE = pathlib.Path(__file__).parent
POOL = 50  # same candidate pool search() uses; MRR counts a miss past it as 0


def embed(texts: list[str]) -> list[list[float]]:
    from openai import OpenAI

    response = OpenAI(api_key=config.OPENAI_API_KEY).embeddings.create(model=config.EMBEDDING_MODEL, input=texts)
    return [item.embedding for item in response.data]


def first_hit(sources: list[str], expect: set[str]) -> int | None:
    """1-based rank of the first expected page, None if absent."""
    return next((i + 1 for i, s in enumerate(sources) if s in expect), None)


def load_questions(path: pathlib.Path) -> list[dict]:
    questions = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    missing = sorted({e for q in questions for e in q["expect"] if not (HERE.parent / e).is_file()})
    if missing:
        sys.exit("páginas esperadas que não existem (renomeadas ou apagadas?):\n  " + "\n  ".join(missing))
    return questions


def top_pages(sources: list[str], n: int = 3) -> list[str]:
    """First n pages in ranking order (rankings are already one entry per page)."""
    return sources[:n]


PRODUCTION = "produção"  # what search_wiki does by default: hybrid over wiki/ only
MODES = ("vetor", "palavra-chave", "híbrida c/ raw", PRODUCTION)
REPORT_MISSES = (PRODUCTION,)


def evaluate(questions: list[dict], embeddings: list[list[float]]) -> tuple[dict[str, list[int | None]], dict[str, list[list[str]]]]:
    """Per mode: rank of the first expected chunk and the top pages, for each question.
    The first three rank over everything (wiki/ + raw/) for comparison; PRODUCTION is the exact call
    search_wiki makes, so its numbers are the ones users get."""
    ranks: dict[str, list[int | None]] = {m: [] for m in MODES}
    tops: dict[str, list[list[str]]] = {m: [] for m in MODES}
    for q, emb in zip(questions, embeddings):
        expect = set(q["expect"])
        with db.read_snapshot():  # same view for ranking and lookup, even while an ingest runs
            by_vector, by_keyword = db.rank_vector(emb, POOL), db.rank_keyword(q["q"], POOL)
            wiki = db.fuse(db.rank_vector(emb, POOL, db.WIKI_ONLY), db.rank_keyword(q["q"], POOL, db.WIKI_ONLY))
            ranked = {
                mode: db.sources_of(db.distinct_pages(ids, POOL))  # one entry per page, like search()
                for mode, ids in (
                    ("vetor", by_vector),
                    ("palavra-chave", by_keyword),
                    ("híbrida c/ raw", db.fuse(by_vector, by_keyword)),
                    (PRODUCTION, wiki),
                )
            }
        for mode, sources in ranked.items():
            ranks[mode].append(first_hit(sources, expect))
            tops[mode].append(top_pages(sources))
    return ranks, tops


def summarize(ranks: list[int | None], k: int) -> str:
    n = len(ranks)
    hit1 = sum(r == 1 for r in ranks) / n
    hitk = sum(r is not None and r <= k for r in ranks) / n
    mrr = sum(1 / r for r in ranks if r) / n
    return f"{hit1:6.0%} {hitk:7.0%} {mrr:6.2f}"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("-k", type=int, default=config.SEARCH_TOP_K, help="top-k results counted as a hit (default: search_wiki's)")
    parser.add_argument("--questions", type=pathlib.Path, default=HERE / "eval_questions.jsonl")
    args = parser.parse_args()

    questions = load_questions(args.questions)
    ranks, tops = evaluate(questions, embed([q["q"] for q in questions]))

    kinds = sorted({q["kind"] for q in questions})
    print(f"{len(questions)} perguntas ({', '.join(f'{sum(q['kind'] == k for q in questions)} {k}' for k in kinds)})\n")
    print(f"{'modo':<16} {'tipo':<10} {'hit@1':>6} {'hit@' + str(args.k):>7} {'MRR':>6}")
    for mode, mode_ranks in ranks.items():
        print(f"{mode:<16} {'todas':<10} {summarize(mode_ranks, args.k)}")
        for kind in kinds:
            sub = [r for r, q in zip(mode_ranks, questions) if q["kind"] == kind]
            print(f"{'':<16} {kind:<10} {summarize(sub, args.k)}")

    for mode in REPORT_MISSES:
        misses = [(q, r, top) for q, r, top in zip(questions, ranks[mode], tops[mode]) if r is None or r > args.k]
        if not misses:
            continue
        # what won instead: a legit page missing from "expect" (fix the eval) or a wrong one (fix the search)?
        print(f"\nfalhas de '{mode}' (fora do top {args.k}), com as páginas que ficaram no topo:")
        for q, r, top in misses:
            print(f"\n  [{'posição ' + str(r) if r else 'fora dos ' + str(POOL)}] {q['q']}")
            print(f"    esperado: {', '.join(q['expect'])}")
            for page in top:
                print(f"    topo:     {page}")

if __name__ == "__main__":
    main()
