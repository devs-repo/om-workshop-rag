"""Load SupportPilot knowledge documents."""

import json
import re
from pathlib import Path

REQUIRED = ("doc_id", "title", "product", "updated_at", "text")


STOPWORDS = frozenset(
    {
        "a", "an", "the", "of", "to", "for", "and", "is", "on", "in", "be",
        "or", "by", "with", "from", "that", "this", "it", "as", "at", "are",
        "not", "do", "how", "what", "when", "who", "my", "your", "i",
        "after", "before", "within", "until", "into", "then", "than",
        "about", "can", "if", "our", "their",
    }
)


def normalize(text: str) -> str:
    """Lowercase and collapse punctuation so retrieval tokens stay stable."""
    lowered = text.lower()
    cleaned = re.sub(r"[^a-z0-9]+", " ", lowered)
    return re.sub(r"\s+", " ", cleaned).strip()


def tokens(text: str) -> list[str]:
    """Content words only. Synonyms are not expanded here; that stays in embed."""
    return [token for token in normalize(text).split() if token not in STOPWORDS and len(token) > 1]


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
        doc["text_norm"] = normalize(doc["text"])
        docs.append(doc)
    return docs
