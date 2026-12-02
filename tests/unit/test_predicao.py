"""Cinco testes unitários de predição. Sem depender do modelo real."""
from unittest.mock import Mock

import numpy as np
import pytest

from src.predicao import (
    carregar_modelo, formatar_percentual, formatar_resultado,
    nome_da_classe, prever_classe,
)


def test_carregar_modelo_ausente(tmp_path):
    # Arrange
    caminho = tmp_path / "nao_existe.joblib"
    # Act / Assert
    with pytest.raises(FileNotFoundError, match="Modelo não encontrado"):
        carregar_modelo(caminho)


@pytest.mark.parametrize("entrada,esperado", [(0.873, "87,3%"), (0.0, "0,0%"), (1.0, "100,0%")])
def test_formatar_percentual_limites(entrada, esperado):
    # Arrange / Act
    resultado = formatar_percentual(entrada)
    # Assert
    assert resultado == esperado, f"{entrada} deveria ser formatado como {esperado}"


def test_nome_da_classe_indice_invalido():
    # Arrange
    classes = ["happy", "sad"]
    # Act / Assert
    with pytest.raises(ValueError, match="fora do intervalo"):
        nome_da_classe(2, classes)


def test_formatar_resultado_traduz_expressao():
    # Arrange / Act
    resultado = formatar_resultado("happy")
    # Assert
    assert resultado == "Felicidade", "happy deve ser exibido como Felicidade"


def test_prever_classe_com_mock():
    # Arrange: isola PCA e SVM, sem carregar o arquivo treinado.
    pca = Mock()
    pca.transform.return_value = np.zeros((1, 2))
    svm = Mock()
    svm.predict.return_value = np.array(["happy"])
    modelo = {"pca": pca, "svm": svm, "classes": ["happy", "sad"]}
    pixels = np.zeros((1, 2304), dtype=np.float32)
    # Act
    resultado = prever_classe(modelo, pixels)
    # Assert
    assert resultado == ["happy"], "a predição simulada deve devolver uma classe válida"
    pca.transform.assert_called_once()
    svm.predict.assert_called_once()
