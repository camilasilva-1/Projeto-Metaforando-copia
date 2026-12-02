"""API do Metaforando: Flask + PCA + SVM."""
from io import BytesIO
from pathlib import Path
import os

import joblib
import cv2
import numpy as np
from flask import Flask, jsonify, request, send_from_directory
from PIL import Image, ImageOps, UnidentifiedImageError

ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = Path(os.getenv("METAFORANDO_MODEL_PATH", str(ROOT / "backend" / "modelo" / "svm_pipeline.joblib")))
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp", "bmp"}
PORT = int(os.getenv("PORT", "5000"))

app = Flask(__name__, static_folder=None)
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

pipeline = None

# O conjunto de treino contém imagens de rostos em 48 x 48 pixels.
# A detecção evita reduzir roupas e cenário junto com o rosto.
face_detector = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)
if face_detector.empty():
    raise RuntimeError("Não foi possível carregar o detector de rostos do OpenCV.")

TRANSLATIONS = {
    "angry": "Raiva", "disgust": "Nojo", "fear": "Medo",
    "happy": "Felicidade", "neutral": "Neutra",
    "sad": "Tristeza", "surprise": "Surpresa",
}


def get_pipeline():
    global pipeline
    if pipeline is None:
        if not MODEL_PATH.is_file():
            raise FileNotFoundError("Modelo SVM não encontrado. Coloque svm_pipeline.joblib em backend/modelo/.")
        saved = joblib.load(MODEL_PATH)
        if not all(key in saved for key in ("svm", "pca", "classes")):
            raise ValueError("Arquivo de modelo sem svm, pca ou classes.")
        pipeline = saved
    return pipeline


@app.get("/")
def home():
    return send_from_directory(ROOT, "index.html")


@app.get("/<path:filename>")
def assets(filename):
    # Só arquivos públicos do site, nunca o modelo ou código interno.
    if filename not in {"index.html", "style.css", "script.js", "grafico.png"}:
        return jsonify({"erro": "Arquivo não encontrado."}), 404
    return send_from_directory(ROOT, filename)


@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "modelo_disponivel": MODEL_PATH.is_file()})


@app.errorhandler(413)
def file_too_large(error):
    return jsonify({"erro": "Imagem muito grande. Limite de 5 MB."}), 413


@app.post("/api/predict")
def predict():
    uploaded = request.files.get("image")
    if uploaded is None or not uploaded.filename:
        return jsonify({"erro": "Selecione uma imagem."}), 400
    extension = uploaded.filename.rsplit(".", 1)[-1].lower() if "." in uploaded.filename else ""
    if extension not in ALLOWED_EXTENSIONS:
        return jsonify({"erro": "Formato inválido. Use PNG, JPG, WEBP ou BMP."}), 400

    try:
        # Limite de pixels protege contra imagens comprimidas maliciosas.
        with Image.open(BytesIO(uploaded.read())) as original:
            if original.width * original.height > 20_000_000:
                return jsonify({"erro": "Imagem com resolução muito alta."}), 400
            image = ImageOps.exif_transpose(original).convert("L")
            grayscale = np.asarray(image, dtype=np.uint8)

            # Detecta rostos na imagem original antes de redimensioná-la.
            detected = face_detector.detectMultiScale(
                grayscale, scaleFactor=1.1, minNeighbors=4, minSize=(30, 30)
            )
            face_found = len(detected) > 0
            if face_found:
                # Usa o maior rosto, caso haja várias pessoas na fotografia.
                x, y, width, height = max(detected, key=lambda face: face[2] * face[3])
                image = image.crop((int(x), int(y), int(x + width), int(y + height)))

            image = image.resize((48, 48), Image.Resampling.BILINEAR)
            pixels = np.asarray(image, dtype=np.float32).reshape(1, 2304) / 255.0
    except (UnidentifiedImageError, OSError, ValueError, Image.DecompressionBombError):
        return jsonify({"erro": "O arquivo não é uma imagem válida."}), 400

    try:
        model = get_pipeline()
        transformed = model["pca"].transform(pixels)
        predicted = model["svm"].predict(transformed)[0]
        classes = model["classes"]
        if isinstance(predicted, (int, np.integer)):
            if predicted < 0 or predicted >= len(classes):
                raise ValueError("Classe prevista fora do intervalo.")
            label = str(classes[int(predicted)])
        else:
            label = str(predicted)
        return jsonify({
            "classe": label,
            "expressao": TRANSLATIONS.get(label.lower(), label),
            "rosto_detectado": bool(face_found),
            "aviso": "Classificação experimental; não é diagnóstico de emoções ou saúde.",
        })
    except (FileNotFoundError, ValueError) as error:
        app.logger.warning("Modelo indisponível: %s", error)
        return jsonify({"erro": "Modelo SVM indisponível ou incompatível. Consulte o README."}), 503
    except Exception:
        app.logger.exception("Falha na inferência")
        return jsonify({"erro": "Erro interno ao classificar a imagem."}), 500


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=PORT, debug=False)
