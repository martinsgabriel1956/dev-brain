import uvicorn
from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings
from openai import OpenAI
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import PlainTextResponse

import config
import db

# FastMCP only accepts localhost Host headers by default (DNS rebinding protection);
# behind Caddy the Host is the public name, so it has to be allowed explicitly.
allowed_hosts = ["127.0.0.1:*", "localhost:*", "[::1]:*"] + ([config.PUBLIC_HOST] if config.PUBLIC_HOST else [])
mcp = FastMCP(
    "oracle",
    transport_security=TransportSecuritySettings(enable_dns_rebinding_protection=True, allowed_hosts=allowed_hosts),
)
openai_client = OpenAI(api_key=config.OPENAI_API_KEY)


@mcp.tool()
def search_wiki(query: str, top_k: int = 5) -> str:
    """Search the personal dev-brain wiki and return the most relevant excerpts with their sources."""
    embedding = openai_client.embeddings.create(
        model=config.EMBEDDING_MODEL, input=query
    ).data[0].embedding

    matches = db.match_documents(embedding, match_count=top_k)
    if not matches:
        return "Nenhum resultado encontrado na wiki para essa consulta."

    parts = [
        f"[{m['source']}] (similaridade: {m['similarity']:.2f})\n{m['content']}"
        for m in matches
    ]
    return "\n\n---\n\n".join(parts)


class BearerAuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        if request.headers.get("authorization") != f"Bearer {config.ORACLE_API_KEY}":
            return PlainTextResponse("Unauthorized", status_code=401)
        return await call_next(request)


if __name__ == "__main__":
    app = mcp.streamable_http_app()
    app.add_middleware(BearerAuthMiddleware)
    uvicorn.run(app, host="127.0.0.1", port=config.PORT)
