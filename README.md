# CiviSense — Production-Grade AI Platform for Civil Infrastructure

CiviSense is a human-written, production-ready reference project tailored for AI Engineers in civil infrastructure.
It demonstrates **R&D → training → deployment → monitoring** across two practical use-cases:

1. **Computer Vision (CV):** Pavement/structure crack & spall scoring from images (OpenCV + optional PyTorch model).
2. **NLP + RAG:** Question-answering over project specs, RFPs, inspection reports, and SOPs (FAISS + TinyLlama).

The stack includes FastAPI services, Prometheus metrics, Evidently drift/quality reports, MLflow tracking, Docker,
Kubernetes manifests, Terraform skeleton, CI pipeline, tests, and thorough documentation.

> This repository avoids any company references and is designed to be easily adapted to different organizations.

---

## Quickstart

```bash
make setup          # venv + dependencies + pre-commit
make demo_data      # copy a few sample images & docs
make train_cv       # (optional) placeholder training; rule-based runs by default
make serve          # starts unified API at http://localhost:8000
make rag            # indexes docs and enables /nlp/ask
make monitor        # generates Evidently drift/quality report
```

### Endpoints

- `GET /health` — health check
- `GET /metrics` — Prometheus metrics
- `POST /cv/predict` — JSON response with crack/spall scores (base64 image or URL)
- `POST /nlp/ask` — RAG Q&A over project docs
- `GET /docs` — Swagger UI

---

## Architecture

```
           Data (images/docs) ─┐
                               ▼
                   ┌──────────────────────┐
                   │ data_pipeline        │  ingest/validate (Pydantic) → parquet
                   └──────────────────────┘
                      │             │
         CV inference │             │ NLP indexing
                      ▼             ▼
             ┌────────────┐   ┌──────────────┐
             │ cv_engine  │   │ rag_indexer  │
             └────────────┘   └──────────────┘
                      │             │
                      └──────┬──────┘
                             ▼
                    ┌────────────────┐
                    │ fastapi app    │  /cv/predict, /nlp/ask, /metrics
                    └────────────────┘
                             │
                             ▼
     MLflow (runs) • Evidently (drift/quality) • Prometheus/Grafana • CI/CD • K8s • Terraform
```

---

## Production Notes

- Swap local storage with S3/Blob + Delta Lake; replace LocalFeatureStore with a managed feature store if needed.
- Add model registry (MLflow, SageMaker, or Vertex AI); add blue/green routing in ingress.
- Replace TinyLlama with your preferred hosted model or quantized LLM if required.
- For CV, a small on-device Torch model can replace the classical baseline once data is labeled.

---

## License

MIT
