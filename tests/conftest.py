"""Fixtures compartilhadas pelos testes."""
import numpy as np
import pytest


@pytest.fixture
def imagem_cinza():
    """Imagem sintética 48x48 em cinza, com pixels de 0 a 255."""
    return np.linspace(0, 255, 48 * 48).reshape(48, 48).astype(np.uint8)


@pytest.fixture
def imagem_rgb():
    """Imagem sintética 30x40 colorida (RGB)."""
    return np.random.default_rng(0).integers(0, 256, size=(30, 40, 3), dtype=np.uint8)


@pytest.fixture
def lote_com_duplicatas():
    """5 imagens: A(happy) repetida, B com rótulos em conflito (sad/angry) e C(neutral)."""
    a = np.full((4, 4), 10, dtype=np.uint8)
    b = np.full((4, 4), 50, dtype=np.uint8)
    c = np.full((4, 4), 90, dtype=np.uint8)
    imagens = [a, a.copy(), b, b.copy(), c]
    rotulos = ["happy", "happy", "sad", "angry", "neutral"]
    return imagens, rotulos
