import pathlib

import uvicorn
from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings
from openai import OpenAI
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import PlainTextResponse

import config
import db
import ingest
import learning

# FastMCP only accepts localhost Host headers by default (DNS rebinding protection);
# behind Caddy the Host is the public name, so it has to be allowed explicitly.
allowed_hosts = ["127.0.0.1:*", "localhost:*", "[::1]:*"] + ([config.PUBLIC_HOST] if config.PUBLIC_HOST else [])
mcp = FastMCP(
    "oracle",
    # tutor methodology, sent to every client on connect; edit the .md and restart the service
    instructions=(pathlib.Path(__file__).parent / "instructions.md").read_text(encoding="utf-8"),
    transport_security=TransportSecuritySettings(enable_dns_rebinding_protection=True, allowed_hosts=allowed_hosts),
)
openai_client = OpenAI(api_key=config.OPENAI_API_KEY)


@mcp.tool()
def search_wiki(query: str, top_k: int = config.SEARCH_TOP_K, include_raw: bool = False) -> str:
    """Search the personal dev-brain wiki (semantic + keyword) and return the most relevant excerpts with their sources.
    Each excerpt starts with 'Page title > Section'; use get_page on the source to read the whole page.
    include_raw=True also searches the raw transcripts the wiki was built from: use it for verbatim quotes
    or when the wiki has nothing on the topic."""
    embedding = openai_client.embeddings.create(
        model=config.EMBEDDING_MODEL, input=query
    ).data[0].embedding

    matches = db.search(embedding, query, k=top_k, prefix="" if include_raw else db.WIKI_ONLY)
    if not matches:
        return "Nenhum resultado encontrado na wiki para essa consulta."

    parts = [f"[{m['source']}] ({m['match']})\n{m['content']}" for m in matches]
    return "\n\n---\n\n".join(parts)


@mcp.tool()
def get_page(page: str) -> str:
    """Return a full page as text: any source search_wiki returns (wiki/... or raw/..., including PDFs and EPUBs)
    or a wiki shorthand like 'imutabilidade' / 'concepts/imutabilidade'. Use it to read a concept in full
    before teaching or quizzing it."""
    path = learning.resolve_page(page)
    if path is None:
        raise ValueError(f"página não encontrada em wiki/ nem em raw/: {page}")
    text = ingest.extract_text(path)
    if not text:
        raise ValueError(f"{page} não tem texto extraível (ex.: PDF só de imagens, sem OCR)")
    return text


@mcp.tool()
def next_reviews(limit: int = 5) -> dict:
    """Concepts due for spaced-repetition review today (oldest first), plus deck size and next due date.
    For each one: get_page it, quiz the user with questions you write from the page, then record_review."""
    return learning.next_reviews(limit)


@mcp.tool()
def record_review(concept: str, grade: int) -> dict:
    """Record how well the user recalled a wiki/concepts/ page and schedule its next review (SM-2).
    grade: 5 perfect, 4 correct after hesitation, 3 correct with difficulty, 2 wrong but familiar once
    shown, 1 wrong, 0 blank. A concept not yet in the deck is added. Returns the next due date."""
    return learning.record_review(concept, grade)


@mcp.prompt()
def revisar() -> str:
    """Sessão de revisão espaçada com os conceitos vencidos hoje."""
    return (
        "Vamos revisar. Chame next_reviews e, para cada conceito vencido, siga o método do oracle: "
        "leia a página com get_page, pergunte uma coisa por vez, dê feedback e registre a nota com record_review. "
        "No fim, resuma as notas e as próximas datas."
    )


@mcp.prompt()
def estudar(tema: str) -> str:
    """Estudar um tema a partir da wiki, terminando com quiz e registro na revisão espaçada."""
    return (
        f"Quero estudar: {tema}. Ache o conceito central na wiki (search_wiki, depois get_page). "
        "Antes de explicar, me pergunte o que eu já sei. Ensine seguindo o método do oracle e termine "
        "com um quiz curto cuja nota vá para record_review."
    )


class BearerAuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        if request.headers.get("authorization") != f"Bearer {config.ORACLE_API_KEY}":
            return PlainTextResponse("Unauthorized", status_code=401)
        return await call_next(request)


if __name__ == "__main__":
    app = mcp.streamable_http_app()
    app.add_middleware(BearerAuthMiddleware)
    uvicorn.run(app, host="127.0.0.1", port=config.PORT)
