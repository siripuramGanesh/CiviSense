from fastapi import FastAPI
from pydantic import BaseModel, Field, HttpUrl
from typing import Optional
import base64, io, requests
import numpy as np, cv2
from PIL import Image
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from starlette.responses import Response
from services.cv_engine.rule_based import analyze_image
from services.rag.retrieve import retrieve
from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

app = FastAPI(title="CiviSense API")

PRED_REQS = Counter("cv_pred_requests_total", "CV prediction requests")
CV_LAT = Histogram("cv_pred_latency_seconds", "CV prediction latency")
RAG_REQS = Counter("rag_requests_total", "RAG requests")
RAG_LAT = Histogram("rag_latency_seconds", "RAG latency")

# Light chat model (downloaded on first run)
model_name = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"
_tok = AutoTokenizer.from_pretrained(model_name)
_mod = AutoModelForCausalLM.from_pretrained(model_name, torch_dtype=torch.float16, device_map="auto")

class ImageInput(BaseModel):
    image_b64: Optional[str] = Field(None, description="Base64-encoded image (jpeg/png)")
    image_url: Optional[HttpUrl] = None

class RAGQuery(BaseModel):
    query: str

@app.get("/health")
def health():
    return {"ok": True}

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)

def load_image(inp: ImageInput) -> np.ndarray:
    if inp.image_b64:
        data = base64.b64decode(inp.image_b64)
        img = Image.open(io.BytesIO(data)).convert("RGB")
        return cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
    if inp.image_url:
        r = requests.get(str(inp.image_url), timeout=10)
        r.raise_for_status()
        img = Image.open(io.BytesIO(r.content)).convert("RGB")
        return cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
    raise ValueError("Provide image_b64 or image_url")

@app.post("/cv/predict")
@CV_LAT.time()
def cv_predict(inp: ImageInput):
    PRED_REQS.inc()
    bgr = load_image(inp)
    res = analyze_image(bgr)
    status = "ok"
    return {"status": status, "crack_score": res.crack_score, "spall_score": res.spall_score, "edges_per_px": res.edges_per_px}

@app.post("/nlp/ask")
@RAG_LAT.time()
def nlp_ask(q: RAGQuery):
    RAG_REQS.inc()
    ctx = retrieve(q.query)
    context = "\n\n".join([c["text"] for c in ctx])
    prompt = f"You are a helpful assistant for civil infrastructure SOPs and RFPs. Context:\n{context}\n\nQ:{q.query}\nA:"
    inp = _tok(prompt, return_tensors="pt").to(_mod.device)
    out = _mod.generate(**inp, max_new_tokens=200, do_sample=False)
    ans = _tok.decode(out[0], skip_special_tokens=True)
    return {"answer": ans.split("A:")[-1].strip(), "sources": [c["meta"] for c in ctx]}
