"""
Hugging Face pretrained model serving (Flask + Waitress)
Model: distilbert-base-uncased-finetuned-sst-2-english (sentiment)

Endpoints:
  GET  /health
  POST /predict  JSON: {"text": "I love this!"}
                Returns JSON with label + score.
"""

import os
from typing import Any, Dict

from flask import Flask, jsonify, request
from waitress import serve
from transformers import pipeline


MODEL_ID = os.getenv("MODEL_ID", "distilbert-base-uncased-finetuned-sst-2-english")
DEVICE = int(os.getenv("DEVICE", "-1"))  # -1 = CPU, 0 = first GPU if available
MAX_LENGTH = int(os.getenv("MAX_LENGTH", "256"))

app = Flask(__name__)

# Load once at startup (container start)
clf = pipeline(
    task="text-classification",
    model=MODEL_ID,
    tokenizer=MODEL_ID,
    device=DEVICE
)

@app.get("/health")
def health() -> Any:
    return jsonify({"status": "ok", "model_id": MODEL_ID})

@app.post("/predict")
def predict() -> Any:
    """
    Body JSON:
      {"text": "some text"}
    """
    if not request.is_json:
        return jsonify({"error": "Request must be JSON"}), 400

    data: Dict[str, Any] = request.get_json(silent=True) or {}
    text = data.get("text", None)

    if text is None or not isinstance(text, str) or not text.strip():
        return jsonify({"error": "Field 'text' must be a non-empty string"}), 400

    pred = clf(text, truncation=True, max_length=MAX_LENGTH)  # list of dicts
    return jsonify({
        "model_id": MODEL_ID,
        "input": text,
        "prediction": pred[0]
    })

def main() -> None:
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", "5000"))
    serve(app, host=host, port=port)

if __name__ == "__main__":
    main()
