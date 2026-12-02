"""Três cenários automatizados com Playwright.

Inicie o Flask antes: python -m app.server
Depois: pytest tests/system/test_sistema.py -v
"""
from io import BytesIO
from pathlib import Path
import os

from PIL import Image
from playwright.sync_api import Page, expect

BASE_URL = os.environ.get("METAFORANDO_BASE_URL", "http://127.0.0.1:5000")
EVIDENCIAS = Path(__file__).resolve().parents[2] / "docs" / "evidencias"


def salvar_evidencia(page, nome):
    EVIDENCIAS.mkdir(parents=True, exist_ok=True)
    page.screenshot(path=str(EVIDENCIAS / nome), full_page=True)


def imagem_png():
    imagem = BytesIO()
    Image.new("RGB", (96, 96), color=(180, 155, 135)).save(imagem, format="PNG")
    return imagem.getvalue()


def enviar_imagem(page):
    page.locator("#imageInput").set_input_files({
        "name": "rosto_teste.png",
        "mimeType": "image/png",
        "buffer": imagem_png(),
    })


def test_pagina_inicial_exibe_titulo_e_objetivo(page: Page):
    # Arrange / Act
    page.goto(BASE_URL)
    # Assert
    expect(page).to_have_title("Reconhecimento de Expressões Faciais - IA")
    expect(page.get_by_role("heading", name="Reconhecimento de Expressões Faciais", exact=True)).to_be_visible()
    expect(page.get_by_text("O objetivo é estudar como modelos de aprendizado de máquina")).to_be_visible()
    salvar_evidencia(page, "sistema_01_pagina_inicial.png")


def test_caminho_feliz_exibe_classificacao_real(page: Page):
    # Arrange
    page.goto(BASE_URL)
    enviar_imagem(page)
    expect(page.locator("#predictButton")).to_be_enabled()
    # Act
    page.locator("#predictButton").click()
    # Assert: a resposta vem do servidor com o modelo SVM, sem mock da API.
    expect(page.locator("#resultBox")).to_contain_text("Expressão prevista:", timeout=60000)
    expect(page.locator("#resultBox")).to_contain_text("Classificação experimental", timeout=60000, ignore_case=True)
    salvar_evidencia(page, "sistema_02_caminho_feliz.png")


def test_previsualizacao_e_remocao_da_imagem(page: Page):
    # Arrange / Act
    page.goto(BASE_URL)
    enviar_imagem(page)
    # Assert
    expect(page.locator("#previewContainer")).to_be_visible()
    expect(page.locator("#predictButton")).to_be_enabled()
    salvar_evidencia(page, "sistema_03_previsualizacao.png")
    page.locator("#removeImage").click()
    expect(page.locator("#previewContainer")).to_be_hidden()
    expect(page.locator("#predictButton")).to_be_disabled()
    expect(page.locator("#imageInput")).to_have_value("")
