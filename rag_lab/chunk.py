"""Split documents into overlapping word windows."""

from rag_lab.load import normalize

WINDOW = 40
OVERLAP = 12


def chunk_document(doc: dict) -> list[dict]:
    words = doc["text"].split()
    if not words:
        return []
    step = max(1, WINDOW - OVERLAP)
    chunks = []
    start = 0
    index = 0
    while start < len(words):
        piece = words[start : start + WINDOW]
        text = " ".join(piece)
        if index == 0:
            text = f"{doc['title']}. {text}"
        chunks.append(
            {
                "chunk_id": f"{doc['doc_id']}#{index}",
                "doc_id": doc["doc_id"],
                "title": doc["title"],
                "product": doc["product"],
                "updated_at": doc["updated_at"],
                "text": text,
                "text_norm": normalize(text),
            }
        )
        index += 1
        if start + WINDOW >= len(words):
            break
        start += step
    return chunks


def chunk_corpus(docs: list[dict]) -> list[dict]:
    chunks = []
    for doc in docs:
        chunks.extend(chunk_document(doc))
    return chunks
