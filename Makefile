setup:
	python -m venv .venv && . .venv/bin/activate && pip install -U pip && pip install -r requirements.txt && pre-commit install
demo_data:
	python -m services.data_pipeline.demo_data
train_cv:
	python -m services.cv_engine.train
serve:
	uvicorn services.api.app:app --host 0.0.0.0 --port 8000
rag:
	python -m services.rag.index_docs
monitor:
	python -m services.monitoring.drift_quality
