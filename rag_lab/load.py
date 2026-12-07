"""Load SupportPilot knowledge documents."""

import json
from pathlib import Path

REQUIRED = ("doc_id", "title", "product", "updated_at", "text")


def load_corpus(path: str | Path) -> list[dict]:
    docs = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        doc = json.loads(line)
        missing = [key for key in REQUIRED if not doc.get(key)]
        if missing:
            raise ValueError(f"{doc.get('doc_id', '?')} missing {missing}")
        docs.append(doc)
    return docs
