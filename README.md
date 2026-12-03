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

Para gerar um relatório HTML de cobertura, execute também:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/unit -v --cov=src --cov-report=html:docs/cobertura_html
```

Abra `docs/cobertura_html/index.html` e registre o resultado da rodada atual.

**Resultados da execução de 02/12/2026:** 34 testes unitários, 4 de integração e 5 de sistema aprovados (43 no total), com 80% de cobertura geral dos módulos `src/`. Consulte `docs/registro_execucao.md` e `docs/relatorio_cobertura_atual.md`. O arquivo `docs/relatorio_cobertura.txt` é um registro histórico de cobertura do pré-processamento. As três capturas automáticas do Playwright já estão disponíveis em `docs/evidencias/`. O plano completo está em `docs/plano_de_teste.md`. Após a revisão das mensagens dos testes, a suíte unitária foi repetida com **34 aprovações e 80% de cobertura**. O relatório HTML está publicado em `docs/cobertura_html/index.html`.

O modelo é experimental; não identifica emoções reais e não faz diagnósticos.

**Equipe:** Giovana, Marcos e Camila.
