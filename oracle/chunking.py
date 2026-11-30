import re

import tiktoken

import config

_encoding = tiktoken.get_encoding("cl100k_base")

_HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
_FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)

# Wiki sections that are only lists of [[links]]: they match every query that mentions a
# linked page's name and crowd out the page that actually explains it.
NAV_SECTIONS = {
    "key sources", "concepts", "entities", "entities & concepts touched", "conceitos",
    "entidades", "conceitos tocados", "entidades mencionadas", "conceitos abordados",
}


def chunk_text(text: str) -> list[str]:
    tokens = _encoding.encode(text)
    if not tokens:
        return []

    chunks = []
    step = config.CHUNK_SIZE_TOKENS - config.CHUNK_OVERLAP_TOKENS
    for start in range(0, len(tokens), step):
        window = tokens[start : start + config.CHUNK_SIZE_TOKENS]
        chunks.append(_encoding.decode(window))
        if start + config.CHUNK_SIZE_TOKENS >= len(tokens):
            break
    return chunks


def _frontmatter(text: str) -> tuple[str | None, list[str], str]:
    """(title, aliases, body). Only the two fields the chunks use; no YAML dependency."""
    m = _FRONTMATTER.match(text)
    if not m:
        return None, [], text
    meta = m.group(1)
    title = re.search(r'^title:\s*"?(.*?)"?\s*$', meta, re.M)
    aliases = re.search(r"^aliases:\s*\[(.*)\]\s*$", meta, re.M)
    names = [a.strip().strip("\"'") for a in aliases.group(1).split(",")] if aliases else []
    return (title.group(1) if title else None), [a for a in names if a], text[m.end() :]


def chunk_markdown(text: str, fallback_title: str) -> list[str]:
    """One chunk per section (split further if long), each prefixed with 'Title (aliases) > H2 > H3'
    so a chunk still says what it is about once cut out of its page."""
    title, aliases, body = _frontmatter(text)
    title = title or fallback_title
    label = f"{title} ({', '.join(aliases)})" if aliases else title

    sections: list[tuple[list[str], list[str]]] = []
    path: list[tuple[int, str]] = []
    lines: list[str] = []
    in_fence = False
    for line in body.splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
        m = None if in_fence else _HEADING.match(line)
        if not m:
            lines.append(line)
            continue
        sections.append(([h for _, h in path], lines))
        level, heading = len(m.group(1)), m.group(2)
        path = [p for p in path if p[0] < level] + [(level, heading)]
        lines = []
    sections.append(([h for _, h in path], lines))

    chunks = []
    for headings, section_lines in sections:
        if headings and headings[-1].strip().lower() in NAV_SECTIONS:
            continue
        content = "\n".join(section_lines).strip()
        if len(content) < 20:
            continue
        # the H1 usually repeats the title
        trail = [h for h in headings if h.strip().lower() != title.strip().lower()]
        header = " > ".join([label, *trail])
        chunks += [f"{header}\n\n{piece}" for piece in chunk_text(content)]
    return chunks
