import pytest
from io import BytesIO
from PIL import Image

from src.validacao import (
    validar_formato,
    validar_conteudo,
    validar_tamanho,
    validar_resolucao,
    validar_integridade_imagem,
    validar_arquivo_completo
)

@pytest.mark.parametrize("nome_arquivo, esperado", [
    ("foto.png", True),
    ("foto.jpg", True),
    ("foto.jpeg", True),
    ("foto.webp", True),
    ("foto.bmp", True),
    ("documento.pdf", False),
    ("arquivo.gif", False),
    ("imagem", False)
])
def test_validar_formato(nome_arquivo, esperado):
    assert validar_formato(nome_arquivo) == esperado

@pytest.mark.parametrize("conteudo, esperado", [
    (b"imagem qualquer", True),
    (b"", False)
])
def test_validar_conteudo(conteudo, esperado):
    arquivo = BytesIO(conteudo)

    assert validar_conteudo(arquivo) == esperado

def test_validar_tamanho():
    arquivo_valido = BytesIO(b"a" * 1024)
    arquivo_vazio = BytesIO(b"")
    arquivo_excedido = BytesIO(b"a" * (5 * 1024 * 1024 + 1))

    assert validar_tamanho(arquivo_valido) is True
    assert validar_tamanho(arquivo_vazio) is False
    assert validar_tamanho(arquivo_excedido) is False

def criar_imagem(largura, altura):
    arquivo = BytesIO()
    imagem = Image.new("RGB", (largura, altura))
    imagem.save(arquivo, format="PNG")
    arquivo.seek(0)
    return arquivo


def test_validar_resolucao():
    imagem_valida = criar_imagem(100, 100)
    imagem_limite = criar_imagem(5000, 4000)
    imagem_excedida = criar_imagem(5001, 4000)

    assert validar_resolucao(imagem_valida) is True
    assert validar_resolucao(imagem_limite) is True
    assert validar_resolucao(imagem_excedida) is False

def test_validar_integridade_imagem():
    imagem_valida = criar_imagem(100, 100)
    imagem_corrompida = BytesIO(b"isso nao e uma imagem")

    assert validar_integridade_imagem(imagem_valida) is True
    assert validar_integridade_imagem(imagem_corrompida) is False

def test_rejeitar_formato_invalido():
    arquivo = criar_imagem(100, 100)

    with pytest.raises(ValueError):
        validar_arquivo_completo("documento.pdf", arquivo)


def test_rejeitar_imagem_corrompida():
    arquivo = BytesIO(b"conteudo corrompido")

    with pytest.raises(ValueError):
        validar_arquivo_completo("imagem.png", arquivo)