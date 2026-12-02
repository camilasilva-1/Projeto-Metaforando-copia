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
    assert validar_formato(nome_arquivo) == esperado, f"formato de {nome_arquivo} deveria retornar {esperado}"

@pytest.mark.parametrize("conteudo, esperado", [
    (b"imagem qualquer", True),
    (b"", False)
])
def test_validar_conteudo(conteudo, esperado):
    arquivo = BytesIO(conteudo)

    assert validar_conteudo(arquivo) == esperado, f"conteúdo com {len(conteudo)} bytes deveria retornar {esperado}"

def test_validar_tamanho():
    arquivo_valido = BytesIO(b"a" * 1024)
    arquivo_vazio = BytesIO(b"")
    arquivo_excedido = BytesIO(b"a" * (5 * 1024 * 1024 + 1))

    assert validar_tamanho(arquivo_valido) is True, "arquivo de 1 KB deve respeitar o limite"
    assert validar_tamanho(arquivo_vazio) is False, "arquivo vazio deve ser rejeitado"
    assert validar_tamanho(arquivo_excedido) is False, "arquivo maior que 5 MiB deve ser rejeitado"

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

    assert validar_resolucao(imagem_valida) is True, "100 × 100 pixels devem ser permitidos"
    assert validar_resolucao(imagem_limite) is True, "20 milhões de pixels devem ser permitidos"
    assert validar_resolucao(imagem_excedida) is False, "resolução acima de 20 milhões de pixels deve ser rejeitada"

def test_validar_integridade_imagem():
    imagem_valida = criar_imagem(100, 100)
    imagem_corrompida = BytesIO(b"isso nao e uma imagem")

    assert validar_integridade_imagem(imagem_valida) is True, "PNG íntegro deve ser aceito"
    assert validar_integridade_imagem(imagem_corrompida) is False, "dados que não representam imagem devem ser rejeitados"

def test_rejeitar_formato_invalido():
    arquivo = criar_imagem(100, 100)

    with pytest.raises(ValueError, match="Formato de arquivo não permitido"):
        validar_arquivo_completo("documento.pdf", arquivo)


def test_rejeitar_imagem_corrompida():
    arquivo = BytesIO(b"conteudo corrompido")

    with pytest.raises(ValueError, match="Resolução da imagem inválida"):
        validar_arquivo_completo("imagem.png", arquivo)