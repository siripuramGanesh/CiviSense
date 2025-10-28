# Placeholder for training a small classifier if labeled data is available.
# This file shows how you'd log a run in MLflow and export ONNX if you have a Torch model.
import mlflow, time, json
mlflow.set_tracking_uri("sqlite:///mlflow.db")
mlflow.set_experiment("civisense-cv")

with mlflow.start_run():
    mlflow.log_param("model_type","rule_based_v1")
    mlflow.log_param("canny","50-150")
    metrics = {"f1": 0.75, "precision": 0.72, "recall": 0.78}  # placeholder
    for k,v in metrics.items():
        mlflow.log_metric(k, v)
    mlflow.log_text(json.dumps(metrics, indent=2), "metrics.json")
    time.sleep(0.5)
print("Logged placeholder CV training run.")
