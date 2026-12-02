"""Funções de predição do Metaforando (PCA + SVM).

Este módulo reaproveita o formato de modelo já usado em backend/app.py.
Não altera nem retreina o classificador.
"""
from pathlib import Path

import joblib
import numpy as np

MODELO_PADRAO = Path(__file__).resolve().parents[1] / "modelos" / "svm_pipeline.joblib"

EXPRESSOES = {
    "angry": "Raiva", "disgust": "Nojo", "fear": "Medo",
    "happy": "Felicidade", "neutral": "Neutra",
    "sad": "Tristeza", "surprise": "Surpresa",
}


def carregar_modelo(caminho=MODELO_PADRAO):
    """Carrega o arquivo treinado, verificando os componentes esperados."""
    caminho = Path(caminho)
    if not caminho.is_file():
        raise FileNotFoundError(f"Modelo não encontrado: {caminho}")
    modelo = joblib.load(caminho)
    if not isinstance(modelo, dict) or not all(
        chave in modelo for chave in ("pca", "svm", "classes")
    ):
        raise ValueError("Modelo incompatível: pca, svm e classes são obrigatórios.")
    return modelo


def nome_da_classe(predicao, classes):
    """Resolve um índice ou uma classe textual sem inventar novas classes."""
    if isinstance(predicao, (int, np.integer)):
        indice = int(predicao)
        if not 0 <= indice < len(classes):
            raise ValueError("Índice de classe fora do intervalo.")
        return str(classes[indice])
    nome = str(predicao)
    if nome not in [str(classe) for classe in classes]:
        raise ValueError("Classe prevista não consta no modelo.")
    return nome


def formatar_percentual(probabilidade):
    """Ex.: 0.873 -> '87,3%'. Apenas formata, não estima probabilidades."""
    valor = float(probabilidade)
    if not np.isfinite(valor) or not 0 <= valor <= 1:
        raise ValueError("Probabilidade deve estar entre 0 e 1.")
    return f"{valor * 100:.1f}%".replace(".", ",")


def prever_classe(modelo, pixels):
    """Executa a PCA e o SVM para imagens pré-processadas no formato (N, 2304)."""
    dados = np.asarray(pixels, dtype=np.float32)
    if dados.ndim != 2 or dados.shape[1] != 48 * 48 or len(dados) == 0:
        raise ValueError("Entrada deve ter formato (N, 2304), com N maior que zero.")
    if not np.all(np.isfinite(dados)) or np.any((dados < 0) | (dados > 1)):
        raise ValueError("Pixels normalizados devem estar entre 0 e 1.")
    transformados = modelo["pca"].transform(dados)
    resultados = modelo["svm"].predict(transformados)
    return [nome_da_classe(item, modelo["classes"]) for item in resultados]


def probabilidades_se_disponiveis(modelo, pixels):
    """Retorna probabilidades reais apenas se o SVM fornecer predict_proba."""
    svm = modelo["svm"]
    if not hasattr(svm, "predict_proba"):
        return None
    dados = np.asarray(pixels, dtype=np.float32)
    if dados.ndim != 2 or dados.shape[1] != 2304:
        raise ValueError("Entrada deve ter formato (N, 2304).")
    transformados = modelo["pca"].transform(dados)
    return np.asarray(svm.predict_proba(transformados), dtype=float)


def formatar_resultado(classe):
    """Tradução legível da expressão prevista na interface."""
    return EXPRESSOES.get(classe.lower(), classe)
