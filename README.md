# Projeto Integrado de Testes de Software — Metaforando

Projeto acadêmico de classificação experimental de expressões faciais por PCA + SVM.

## Estrutura conforme o PDF da disciplina

```text
app/                    aplicação web e backend Flask
src/
    preprocessamento.py
    validacao.py
    predicao.py
modelos/                svm_pipeline.joblib
tests/
    conftest.py
    unit/
    integration/
    system/
docs/                   plano, resultados, cobertura e defeitos
requirements.txt
README.md
```

## Instalação no Windows (PowerShell)

Na pasta raiz, com Python 3.12:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m playwright install chromium
```

## Iniciar aplicação

```powershell
.\.venv\Scripts\python.exe -m app.server
```

Abra http://127.0.0.1:5000. Não abra o HTML como arquivo local, pois a classificação precisa do Flask.

## Testes

Na raiz do projeto:

```powershell
# Unitários + cobertura de src/
.\.venv\Scripts\python.exe -m pytest tests/unit -v --cov=src --cov-report=term-missing
# Integração com API e modelo real
.\.venv\Scripts\python.exe -m pytest tests/integration -v
# Sistema com Playwright: manter o Flask aberto em outro terminal
.\.venv\Scripts\python.exe -m pytest tests/system -v
```

As capturas dos testes de sistema da Camila serão geradas em `docs/evidencias/`. Registre resultados e defeitos em `docs/` após executar. O relatório de cobertura já existente (93%) corresponde apenas ao pré-processamento, não à cobertura geral atual.

O modelo é experimental; não identifica emoções reais e não faz diagnósticos.

**Equipe:** Giovana, Marcos e Camila.
