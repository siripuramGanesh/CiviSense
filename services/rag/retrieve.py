from pathlib import Path
import json, faiss, yaml
from sentence_transformers import SentenceTransformer

cfg = yaml.safe_load(Path("configs/rag.yaml").read_text())
INDEX = Path("data/rag/index.faiss")
META = Path("data/rag/meta.json")
MODEL = SentenceTransformer(cfg["embedder"])

index = faiss.read_index(INDEX.as_posix())
metas = json.loads(META.read_text())['metas']

def retrieve(query: str, k: int|None=None):
    if k is None: k = cfg["k"]
    q = MODEL.encode([query], convert_to_numpy=True, normalize_embeddings=True)
    D, I = index.search(q, k)
    results = []
    for idx in I[0]:
        m = metas[int(idx)]
        text = Path(m["path"]).read_text(encoding="utf-8")[m["i"]*cfg["chunk_chars"]:(m["i"]+1)*cfg["chunk_chars"]]
        results.append({"text": text, "meta": m})
    return results
