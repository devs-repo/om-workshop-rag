# Step 03 · Document loader

## Explain
load_corpus reads one JSON object per line and rejects a row that is missing an id, title, product, date, or text. A bad row should fail loudly instead of becoming a silent empty chunk. Run this from the lab workspace, the folder that contains data and rag_lab.

## Run
```text
python -c "from rag_lab.load import load_corpus; docs=load_corpus('data/corpus.jsonl'); print(len(docs), docs[0]['doc_id'])"
```

## Expect
111 pol-refund
