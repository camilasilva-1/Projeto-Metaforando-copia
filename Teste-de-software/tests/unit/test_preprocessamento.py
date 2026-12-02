"""Testes unitários de src/preprocessamento.py (padrão AAA: Arrange, Act, Assert)."""
import numpy as np
import pytest

from src.preprocessamento import (
    TAMANHO_PADRAO,
    normalizar,
    para_cinza,
    preparar_imagem,
    redimensionar,
    remover_duplicatas,
)


# ---------- normalizar ----------
def test_normalizar_deixa_pixels_entre_0_e_1(imagem_cinza):
    # Arrange: imagem_cinza vem da fixture (pixels de 0 a 255)
    # Act
    resultado = normalizar(imagem_cinza)
    # Assert
    assert resultado.min() >= 0.0 and resultado.max() <= 1.0, "pixels devem ficar entre 0 e 1"
    assert resultado.dtype == np.float32, "o resultado deve ser float32"


@pytest.mark.parametrize("pixel, esperado", [(0, 0.0), (255, 1.0)])  # AVL: limites válidos
def test_normalizar_valores_limite_validos(pixel, esperado):
    # Arrange
    img = np.array([[pixel]], dtype=np.uint8)
    # Act
    resultado = normalizar(img)
    # Assert
    assert resultado[0, 0] == pytest.approx(esperado), f"pixel {pixel} deveria virar {esperado}"


@pytest.mark.parametrize("pixel", [-1, 256])  # AVL: logo fora dos limites
def test_normalizar_rejeita_pixels_fora_da_faixa(pixel):
    # Arrange
    img = np.array([[pixel]], dtype=np.int16)
    # Act + Assert
    with pytest.raises(ValueError):
        normalizar(img)


# ---------- redimensionar ----------
@pytest.mark.parametrize("formato", [(10, 10), (48, 48), (100, 60)])  # PE: menor, igual e maior
def test_redimensionar_sempre_devolve_48x48(formato):
    # Arrange
    img = np.zeros(formato, dtype=np.uint8)
    # Act
    resultado = redimensionar(img)
    # Assert
    assert resultado.shape == TAMANHO_PADRAO, f"entrada {formato} deveria virar {TAMANHO_PADRAO}"


# ---------- para_cinza ----------
def test_para_cinza_converte_rgb_em_imagem_2d(imagem_rgb):
    # Arrange: imagem_rgb vem da fixture (30x40x3)
    # Act
    resultado = para_cinza(imagem_rgb)
    # Assert
    assert resultado.shape == (30, 40), "a saída deve ser 2D, sem o canal de cor"


def test_para_cinza_rejeita_formato_invalido():
    # Arrange: 2 canais não é nem cinza nem RGB
    img = np.zeros((4, 4, 2), dtype=np.uint8)
    # Act + Assert
    with pytest.raises(ValueError):
        para_cinza(img)


# ---------- remover_duplicatas ----------
def test_remover_duplicatas_mantem_so_uma_copia_e_descarta_conflitos(lote_com_duplicatas):
    # Arrange
    imagens, rotulos = lote_com_duplicatas
    # Act
    limpas, rotulos_limpos = remover_duplicatas(imagens, rotulos)
    # Assert
    assert list(rotulos_limpos) == ["happy", "neutral"], (
        "deve sobrar 1 'happy' (cópia removida) e 'neutral'; o par sad/angry (conflito) sai"
    )
    assert len(limpas) == 2, "imagens e rótulos devem continuar com o mesmo tamanho"


# ---------- preparar_imagem (pipeline) ----------
def test_preparar_imagem_devolve_48x48_normalizada(imagem_rgb):
    # Arrange: imagem_rgb vem da fixture (30x40 colorida)
    # Act
    resultado = preparar_imagem(imagem_rgb)
    # Assert
    assert resultado.shape == TAMANHO_PADRAO, "tamanho final deve ser 48x48"
    assert 0.0 <= resultado.min() and resultado.max() <= 1.0, "valores finais entre 0 e 1"
