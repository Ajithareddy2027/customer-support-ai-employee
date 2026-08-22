import os
import re
from pathlib import Path

KB_DIR = Path(__file__).resolve().parent.parent / "data" / "knowledge_base"

def _chunks():
    items = []
    for path in sorted(KB_DIR.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        for block in re.split(r"\n\s*\n", text):
            block = block.strip()
            if block:
                items.append((path.name, block))
    return items

def _tokens(text):
    return set(re.findall(r"[a-z0-9]+", text.lower()))

def retrieve_context(query, top_k=3):
    q = _tokens(query)
    scored = []
    for source, chunk in _chunks():
        overlap = len(q & _tokens(chunk))
        if overlap:
            scored.append((overlap, source, chunk))
    scored.sort(reverse=True)
    selected = scored[:top_k]
    context = "\n\n".join(f"[{s}]\n{c}" for _, s, c in selected)
    sources = list(dict.fromkeys(s for _, s, _ in selected))
    return context, sources
