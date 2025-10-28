from pathlib import Path
import json, faiss
from sentence_transformers import SentenceTransformer
import yaml

cfg = yaml.safe_load(Path("configs/rag.yaml").read_text())
DOCS = Path("data/docs"); DOCS.mkdir(parents=True, exist_ok=True)
INDEX = Path("data/rag/index.faiss"); INDEX.parent.mkdir(parents=True, exist_ok=True)
META = Path("data/rag/meta.json"); META.parent.mkdir(parents=True, exist_ok=True)

MODEL = SentenceTransformer(cfg["embedder"])

chunks, metas = [], []
for p in DOCS.rglob("*.md"):
    text = p.read_text(encoding="utf-8")
    L = cfg["chunk_chars"]
    parts = [text[i:i+L] for i in range(0, len(text), L)]
    for i, chunk in enumerate(parts):
        chunks.append(chunk); metas.append({"path": p.as_posix(), "i": i})

if not chunks:
    (DOCS/"readme.md").write_text("Project docs placeholder.", encoding="utf-8")
    chunks = ["Project docs placeholder."]; metas = [{"path": (DOCS/'readme.md').as_posix(), "i": 0}]

emb = MODEL.encode(chunks, convert_to_numpy=True, normalize_embeddings=True)
index = faiss.IndexFlatIP(emb.shape[1]); index.add(emb)
faiss.write_index(index, INDEX.as_posix())
META.write_text(json.dumps({"metas": metas}))
print(f"Indexed {len(chunks)} chunks → {INDEX}")
