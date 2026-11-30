"""Measures search quality on eval_questions.jsonl against the real brain.db.

    python eval_search.py            # hit@1, hit@5 and MRR per mode (vector, keyword, hybrid)
    python eval_search.py -k 10

A question "hits" when a chunk from one of its expected pages shows up in the top k chunks, which is
what search_wiki hands the client. Read-only on the DB; embeds the questions in one OpenAI call.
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
    """1-based rank of the first chunk from an expected page, None if absent."""
    return next((i + 1 for i, s in enumerate(sources) if s in expect), None)


def load_questions(path: pathlib.Path) -> list[dict]:
    questions = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    missing = sorted({e for q in questions for e in q["expect"] if not (HERE.parent / e).is_file()})
    if missing:
        sys.exit("páginas esperadas que não existem (renomeadas ou apagadas?):\n  " + "\n  ".join(missing))
    return questions


def evaluate(questions: list[dict], embeddings: list[list[float]]) -> dict[str, list[int | None]]:
    ranks: dict[str, list[int | None]] = {"vetor": [], "palavra-chave": [], "híbrida": []}
    for q, emb in zip(questions, embeddings):
        expect = set(q["expect"])
        with db.read_snapshot():  # same view for ranking and lookup, even while an ingest runs
            by_vector, by_keyword = db.rank_vector(emb, POOL), db.rank_keyword(q["q"], POOL)
            for mode, ids in (("vetor", by_vector), ("palavra-chave", by_keyword), ("híbrida", db.fuse(by_vector, by_keyword))):
                ranks[mode].append(first_hit(db.sources_of(ids[:POOL]), expect))
    return ranks


def summarize(ranks: list[int | None], k: int) -> str:
    n = len(ranks)
    hit1 = sum(r == 1 for r in ranks) / n
    hitk = sum(r is not None and r <= k for r in ranks) / n
    mrr = sum(1 / r for r in ranks if r) / n
    return f"{hit1:6.0%} {hitk:7.0%} {mrr:6.2f}"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("-k", type=int, default=5, help="top-k chunks counted as a hit (default 5, like search_wiki)")
    parser.add_argument("--questions", type=pathlib.Path, default=HERE / "eval_questions.jsonl")
    args = parser.parse_args()

    questions = load_questions(args.questions)
    ranks = evaluate(questions, embed([q["q"] for q in questions]))

    kinds = sorted({q["kind"] for q in questions})
    print(f"{len(questions)} perguntas ({', '.join(f'{sum(q['kind'] == k for q in questions)} {k}' for k in kinds)})\n")
    print(f"{'modo':<14} {'tipo':<10} {'hit@1':>6} {'hit@' + str(args.k):>7} {'MRR':>6}")
    for mode, mode_ranks in ranks.items():
        print(f"{mode:<14} {'todas':<10} {summarize(mode_ranks, args.k)}")
        for kind in kinds:
            sub = [r for r, q in zip(mode_ranks, questions) if q["kind"] == kind]
            print(f"{'':<14} {kind:<10} {summarize(sub, args.k)}")

    misses = [(q, r) for q, r in zip(questions, ranks["híbrida"]) if r is None or r > args.k]
    if misses:
        print(f"\nfalhas da híbrida (fora do top {args.k}):")
        for q, r in misses:
            print(f"  [{'posição ' + str(r) if r else 'fora dos ' + str(POOL)}] {q['q']}")


if __name__ == "__main__":
    main()
