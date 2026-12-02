"""Pré-processamento das imagens do projeto de reconhecimento de expressões faciais.
"""
import hashlib

import numpy as np
from PIL import Image

TAMANHO_PADRAO = (48, 48)  # (altura, largura), o padrão da base


def para_cinza(img):
    """Converte uma imagem RGB/RGBA para escala de cinza (2D). Imagem 2D é devolvida como está."""
    img = np.asarray(img)
    if img.ndim == 2:
        return img
    if img.ndim == 3 and img.shape[2] in (3, 4):
        r, g, b = img[..., 0], img[..., 1], img[..., 2]
        cinza = 0.299 * r + 0.587 * g + 0.114 * b
        return np.rint(cinza).astype(np.uint8)
    raise ValueError(f"Formato de imagem inválido: shape {img.shape}")


def redimensionar(img, tamanho=TAMANHO_PADRAO):
    """Redimensiona uma imagem em cinza (2D) para o tamanho (altura, largura)."""
    img = np.asarray(img)
    if img.ndim != 2:
        raise ValueError("redimensionar espera uma imagem 2D (escala de cinza)")
    altura, largura = tamanho
    pil = Image.fromarray(img.astype(np.uint8)).resize((largura, altura), Image.BILINEAR)
    return np.array(pil)


def normalizar(img):
    """Divide os pixels por 255, deixando os valores entre 0 e 1 (float32)."""
    arr = np.asarray(img)
    if arr.size == 0:
        raise ValueError("imagem vazia")
    if arr.min() < 0 or arr.max() > 255:
        raise ValueError("pixels devem estar entre 0 e 255")
    return arr.astype("float32") / 255.0


def remover_duplicatas(imagens, rotulos):
    """Remove imagens duplicadas.

    - mesma imagem com o MESMO rótulo: mantém só uma cópia;
    - mesma imagem com rótulos DIFERENTES (conflito): remove todas.
    Devolve (imagens, rotulos) limpos, na ordem original.
    """
    grupos = {}
    for i, img in enumerate(imagens):
        chave = hashlib.sha256(np.ascontiguousarray(img).tobytes()).hexdigest()
        grupos.setdefault(chave, []).append(i)

    manter = []
    for indices in grupos.values():
        if len({rotulos[i] for i in indices}) > 1:  # conflito de rótulo
            continue
        manter.append(indices[0])
    manter = np.array(sorted(manter), dtype=int)

    return np.asarray(imagens)[manter], np.asarray(rotulos)[manter]


def preparar_imagem(img, tamanho=TAMANHO_PADRAO):
    """Pipeline completo de UMA imagem: cinza -> 48x48 -> normalizada (0 a 1)."""
    return normalizar(redimensionar(para_cinza(img), tamanho))
