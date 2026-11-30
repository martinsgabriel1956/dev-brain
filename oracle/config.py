import os

from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.environ["OPENAI_API_KEY"]
ORACLE_API_KEY = os.environ["ORACLE_API_KEY"]

DB_PATH = os.environ.get("DB_PATH") or os.path.join(os.path.dirname(__file__), "brain.db")
PORT = int(os.environ.get("PORT") or 8000)
# Public hostname clients use (e.g. srv123.hstgr.cloud). The MCP SDK rejects any other Host header.
PUBLIC_HOST = os.environ.get("PUBLIC_HOST")

EMBEDDING_MODEL = "text-embedding-3-small"
EMBEDDING_DIMENSIONS = 1536

CHUNK_SIZE_TOKENS = 500
# results per search_wiki call (distinct pages). eval_search.py: hit@5 88%, hit@8 100% in production mode.
SEARCH_TOP_K = 8
CHUNK_OVERLAP_TOKENS = 50
# Bump when chunking changes: it is part of the file hash, so every file gets re-ingested once.
CHUNKING_VERSION = 2
# OpenAI caps a request at 300k tokens: 256 chunks x 500 tokens stays well under it
EMBEDDING_BATCH_SIZE = 256

# Meta/navigation files with no standalone knowledge content — excluded from ingestion.
EXCLUDED_FILENAMES = {"log.md", "index.md"}

INGESTIBLE_EXTENSIONS = {".md", ".pdf", ".epub"}

WIKI_ROOT = os.path.join(os.path.dirname(__file__), "..", "wiki")
RAW_ROOT = os.path.join(os.path.dirname(__file__), "..", "raw")
