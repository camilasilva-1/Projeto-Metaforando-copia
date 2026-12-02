"""Dois testes de integração da Pessoa C com o arquivo SVM/PCA REAL."""
import numpy as np
import pytest

from src.predicao import carregar_modelo, prever_classe, probabilidades_se_disponiveis


@pytest.fixture(scope="module")
def modelo_real():
    return carregar_modelo()


@pytest.fixture
def imagem_normalizada():
    # 48x48 pixels em tons de cinza, no formato já usado pelo backend.
    return np.linspace(0, 1, 2304, dtype=np.float32).reshape(1, 2304)


def test_modelo_real_retorna_classe_valida(modelo_real, imagem_normalizada):
    # Arrange
    classes = [str(classe) for classe in modelo_real["classes"]]
    # Act
    resultado = prever_classe(modelo_real, imagem_normalizada)
    # Assert
    assert len(resultado) == 1, "uma imagem deve gerar uma única classificação"
    assert resultado[0] in classes, "classe deve pertencer ao conjunto treinado"


def test_modelo_real_deterministico_e_probabilidades_se_existirem(modelo_real, imagem_normalizada):
    # Arrange / Act
    primeira = prever_classe(modelo_real, imagem_normalizada)
    segunda = prever_classe(modelo_real, imagem_normalizada)
    # Assert
    assert primeira == segunda, "mesma entrada deve gerar a mesma saída"
    probabilidades = probabilidades_se_disponiveis(modelo_real, imagem_normalizada)
    if probabilidades is not None:
        assert probabilidades.shape == (1, len(modelo_real["classes"])), "uma probabilidade por classe"
        assert np.all((0 <= probabilidades) & (probabilidades <= 1)), "probabilidades na faixa 0 a 1"
        assert float(probabilidades.sum(axis=1)[0]) == pytest.approx(1.0, abs=1e-5), "soma deve ser 1"
    else:
        # Este SVM pode ter sido treinado sem probability=True.
        # Nesse caso não se deve inventar probabilidades.
        assert not hasattr(modelo_real["svm"], "predict_proba"), "sem suporte a predict_proba"
