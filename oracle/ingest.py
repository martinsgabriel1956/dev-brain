import argparse
import hashlib
import pathlib
import sys

import ebooklib
from bs4 import BeautifulSoup
from ebooklib import epub
from openai import OpenAI
from pypdf import PdfReader

import config
import db
from chunking import chunk_markdown

openai_client = OpenAI(api_key=config.OPENAI_API_KEY)


def embed_batch(texts: list[str]) -> list[list[float]]:
    embeddings = []
    for i in range(0, len(texts), config.EMBEDDING_BATCH_SIZE):
        batch = texts[i : i + config.EMBEDDING_BATCH_SIZE]
        response = openai_client.embeddings.create(model=config.EMBEDDING_MODEL, input=batch)
        embeddings += [item.embedding for item in response.data]
    return embeddings


def extract_epub_text(path: pathlib.Path) -> str:
    book = epub.read_epub(str(path))
    parts = []
    for item in book.get_items():
        if item.get_type() == ebooklib.ITEM_DOCUMENT:
            soup = BeautifulSoup(item.get_content(), "html.parser")
            parts.append(soup.get_text(separator="\n"))
    return "\n\n".join(parts).strip()


def extract_text(path: pathlib.Path) -> str:
    if path.suffix == ".pdf":
        reader = PdfReader(str(path))
        return "\n\n".join(page.extract_text() or "" for page in reader.pages).strip()
    if path.suffix == ".epub":
        return extract_epub_text(path)
    return path.read_text(encoding="utf-8", errors="ignore").strip()


def ingest_file(path: pathlib.Path, source: str) -> int | None:
    """Returns chunks written, or None when the file is unchanged since the last ingest."""
    sha256 = hashlib.sha256(f"chunking-v{config.CHUNKING_VERSION}\n".encode() + path.read_bytes()).hexdigest()
    if db.source_hash(source) == sha256:
        return None

    text = extract_text(path)
    chunks = chunk_markdown(text, path.stem) if text else []
    embeddings = embed_batch(chunks) if chunks else []
    db.replace_source(source, sha256, chunks, embeddings)
    return len(chunks)


def iter_source_files(root: pathlib.Path):
    if not root.exists():
        return
    for ext in config.INGESTIBLE_EXTENSIONS:
        for path in root.rglob(f"*{ext}"):
            if path.name in config.EXCLUDED_FILENAMES:
                continue
            yield path


def main() -> None:
    parser = argparse.ArgumentParser(description="Ingest wiki/raw content into the oracle vector store")
    parser.add_argument(
        "--source",
        choices=["wiki", "raw", "all"],
        default="all",
        help="Which directory tree to ingest (default: all)",
    )
    args = parser.parse_args()

    roots = []
    if args.source in ("wiki", "all"):
        roots.append(pathlib.Path(config.WIKI_ROOT).resolve())
    if args.source in ("raw", "all"):
        roots.append(pathlib.Path(config.RAW_ROOT).resolve())

    if db.ensure_embedding_model(config.EMBEDDING_MODEL):
        print(f"  embedding model changed to {config.EMBEDDING_MODEL}: re-embedding everything", file=sys.stderr)

    changed = unchanged = total_chunks = 0
    for root in roots:
        if not root.exists():  # never prune a whole tree just because it isn't checked out
            print(f"  {root}: not found, skipped", file=sys.stderr)
            continue
        seen = set()
        for path in iter_source_files(root):
            source = str(path.relative_to(root.parent))
            seen.add(source)
            n = ingest_file(path, source)
            if n is None:
                unchanged += 1
                continue
            print(f"  {source}: {n} chunks", file=sys.stderr)
            changed += 1
            total_chunks += n
        for source in db.prune(f"{root.name}/", seen):
            print(f"  {source}: removed", file=sys.stderr)

    print(f"Ingested {changed} changed files ({total_chunks} chunks), skipped {unchanged} unchanged.")


if __name__ == "__main__":
    main()
