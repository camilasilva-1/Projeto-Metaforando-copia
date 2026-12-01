"""Testes básicos da API sem depender do SVM treinado."""
from io import BytesIO
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "backend"))
import app as module


class DummyPCA:
    def transform(self, data):
        assert data.shape == (1, 2304)
        assert np.all((data >= 0) & (data <= 1))
        return np.zeros((1, 100), dtype=np.float32)


class DummySVM:
    def predict(self, data):
        assert data.shape == (1, 100)
        return np.array([3])


def make_image():
    buffer = BytesIO()
    Image.new("RGB", (80, 90), "white").save(buffer, format="PNG")
    buffer.seek(0)
    return buffer


def test_health():
    with module.app.test_client() as client:
        response = client.get("/api/health")
        assert response.status_code == 200
        assert response.get_json()["status"] == "ok"


def test_predict_valid(monkeypatch):
    monkeypatch.setattr(module, "get_pipeline", lambda: {
        "pca": DummyPCA(),
        "svm": DummySVM(),
        "classes": ["angry", "disgust", "fear", "happy", "neutral", "sad", "surprise"],
    })
    with module.app.test_client() as client:
        response = client.post("/api/predict", data={"image": (make_image(), "rosto.png")})
        assert response.status_code == 200
        assert response.get_json()["expressao"] == "Felicidade"


def test_reject_invalid_content():
    with module.app.test_client() as client:
        response = client.post("/api/predict", data={
            "image": (BytesIO(b"nao e imagem"), "falso.png"),
        })
        assert response.status_code == 400


def test_reject_missing_file():
    with module.app.test_client() as client:
        response = client.post("/api/predict")
        assert response.status_code == 400


def test_internal_code_not_public():
    with module.app.test_client() as client:
        assert client.get("/backend/app.py").status_code == 404
