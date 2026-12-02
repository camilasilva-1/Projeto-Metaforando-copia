from io import BytesIO

from PIL import Image

from app import server as modulo_app
from app.server import app

def criar_imagem():
    arquivo = BytesIO()

    imagem = Image.new("RGB", (100, 100), color="white")
    imagem.save(arquivo, format="PNG")

    arquivo.seek(0)
    return arquivo

def configurar_cliente():
    app.config["TESTING"] = True
    return app.test_client()

class ModeloFalso:
    def transform(self, pixels):
        return pixels


class ClassificadorFalso:
    def predict(self, pixels):
        return ["happy"]


def criar_modelo_falso():
    return {
        "pca": ModeloFalso(),
        "svm": ClassificadorFalso(),
        "classes": ["happy"]
    }

def test_pipeline_com_imagem_valida(monkeypatch):
    cliente = configurar_cliente()

    monkeypatch.setattr(
        modulo_app,
        "get_pipeline",
        criar_modelo_falso
    )

    resposta = cliente.post(
        "/api/predict",
        data={
            "image": (criar_imagem(), "teste.png")
        },
        content_type="multipart/form-data"
    )

    assert resposta.status_code == 200

    dados = resposta.get_json()

    assert dados["classe"] == "happy"
    assert dados["expressao"] == "Felicidade"
    assert "rosto_detectado" in dados

def test_pipeline_rejeita_imagem_corrompida():
    cliente = configurar_cliente()

    resposta = cliente.post(
        "/api/predict",
        data={
            "image": (BytesIO(b"conteudo corrompido"), "imagem.png")
        },
        content_type="multipart/form-data"
    )

    assert resposta.status_code == 400