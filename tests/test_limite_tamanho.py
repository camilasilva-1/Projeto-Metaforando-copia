from pathlib import Path
from io import BytesIO

from PIL import Image
from playwright.sync_api import Page, expect


def criar_imagem():
    arquivo = BytesIO()

    imagem = Image.new("RGB", (100, 100), color="white")
    imagem.save(arquivo, format="PNG")

    return arquivo.getvalue()

def test_limite_tamanho_imagem(page: Page):

    caminho_html = (
        Path(__file__).resolve().parent.parent
        / "index.html"
    )

    page.goto(caminho_html.as_uri())

    conteudo = criar_imagem()

    limite = 5 * 1024 * 1024

    imagem_limite = conteudo + b"\0" * (limite - len(conteudo))
    imagem_excedida = imagem_limite + b"\0"

    input_arquivo = page.locator("#imageInput")
    resultado = page.locator("#resultBox")
    botao_analisar = page.locator("#predictButton")

    input_arquivo.set_input_files({
        "name": "imagem_limite.png",
        "mimeType": "image/png",
        "buffer": imagem_limite
    })

    expect(resultado).to_have_text(
        "Imagem pronta para analisar."
    )

    expect(botao_analisar).to_be_enabled()

    input_arquivo.set_input_files({
        "name": "imagem_excedida.png",
        "mimeType": "image/png",
        "buffer": imagem_excedida
    })

    expect(resultado).to_have_text(
        "Imagem muito grande. O limite é 5 MB."
    )

    expect(botao_analisar).to_be_disabled()