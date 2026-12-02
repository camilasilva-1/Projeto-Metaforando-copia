
from pathlib import Path
from playwright.sync_api import Page, expect


def test_rejeitar_arquivo_invalido(page: Page):

    # 1. Localiza e abre a aplicação
    caminho_html = (
    Path(__file__).resolve().parent.parent
    / "index.html"
)

    page.goto(caminho_html.as_uri())

    input_arquivo = page.locator("#imageInput")

    input_arquivo.set_input_files({
        "name": "teste.txt",
        "mimeType": "text/plain",
        "buffer": b"Arquivo de teste invalido"
    })

    # 2. Prepara a captura da mensagem de alerta
    resultado = page.locator("#resultBox")

    expect(resultado).to_have_text(
        "Selecione um arquivo de imagem válido."
    )

    # 6. Confirma que o arquivo foi rejeitado
    expect(input_arquivo).to_have_value("")

    # 7. Confirma que a pré-visualização não apareceu
    preview_container = page.locator("#previewContainer")
    expect(preview_container).to_be_hidden()
