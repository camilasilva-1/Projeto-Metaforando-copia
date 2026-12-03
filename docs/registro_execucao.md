# Registro de execução dos testes

**Projeto:** Metaforando — Reconhecimento de Expressões Faciais  
**Data da execução:** 02/12/2026  
**Ambiente:** Windows, VS Code, Python 3.12.10, pytest 9.2.0, pytest-cov 7.1.0 e pytest-playwright 0.10.0, navegador Chromium.  
**Origem dos dados:** saídas do terminal do VS Code enviadas pela equipe. Os resultados correspondem a três comandos executados separadamente, e não a uma execução única.

## Resumo

| Nível | Casos executados | Aprovados | Falhas | Status |
|---|---:|---:|---:|---|
| Unitário | 34 | 34 | 0 | Aprovado |
| Integração | 4 | 4 | 0 | Aprovado |
| Sistema | 5 | 5 | 0 | Aprovado |
| **Total** | **43** | **43** | **0** | **Aprovado** |

### EX01 — Testes unitários e cobertura

**Comando:** `.\.venv\Scripts\python.exe -m pytest tests/unit -v --cov=src --cov-report=term-missing`

**Resultado obtido:** 34 testes aprovados em 2,78 s. Cobertura total de **80%**, acima da meta de 70% do documento.

| Módulo | Instruções | Não cobertas | Cobertura |
|---|---:|---:|---:|
| `src/predicao.py` | 48 | 17 | 65% |
| `src/preprocessamento.py` | 41 | 3 | 93% |
| `src/validacao.py` | 58 | 9 | 84% |
| **Total** | **147** | **29** | **80%** |

**Status:** Aprovado. **Observação:** a cobertura de predição isoladamente é 65%; a cobertura geral dos módulos `src/` é 80%.

### EX02 — Testes de integração

**Comando:** `.\.venv\Scripts\python.exe -m pytest tests/integration -v`

**Resultado obtido:** 4 testes aprovados em 26,28 s.

| Teste | Resultado |
|---|---|
| Envio de imagem válida pela API | Aprovado |
| Rejeição de imagem corrompida | Aprovado |
| Predição com o modelo real e classe válida | Aprovado |
| Determinismo da inferência e probabilidades, quando disponíveis | Aprovado |

**Status:** Aprovado. **Observação:** a verificação das probabilidades é condicional à disponibilidade de `predict_proba` no modelo SVM; o resultado aprovado não comprova, por si só, que o modelo forneça probabilidades.

### EX03 — Testes de sistema

**Comando:** `.\.venv\Scripts\python.exe -m pytest tests/system -v`

**Pré-condição:** aplicação Flask iniciada com `.\.venv\Scripts\python.exe -m app.server`.

**Resultado obtido:** 5 testes aprovados em 13,50 s, com **1 aviso** do pytest/plugin Playwright relacionado à futura remoção do uso de fixture de escopo de sessão como método de instância.

| Cenário | Resultado | Evidência prevista |
|---|---|---|
| Arquivo inválido rejeitado | Aprovado | Log do pytest |
| Arquivo no limite de tamanho | Aprovado | Log do pytest |
| Página inicial exibe título e objetivo | Aprovado | `docs/evidencias/sistema_01_pagina_inicial.png` |
| Classificação apresentada na interface | Aprovado | `docs/evidencias/sistema_02_caminho_feliz.png` |
| Pré-visualização e remoção da imagem | Aprovado | `docs/evidencias/sistema_03_previsualizacao.png` |

**Status:** Aprovado. **Observação:** o aviso não impediu a execução. Os três PNGs foram gerados localmente e publicados em `docs/evidencias/` no GitHub.

## Registro de defeitos e observações

- Não houve falha nos 43 testes da execução informada.
- Existe um aviso de compatibilidade futura do plugin Playwright/pytest, sem falha atual.
- O histórico de defeitos corrigidos está em `docs/registro_defeitos.md`.
- Três PNGs do navegador anexados ao GitHub em `docs/evidencias/`. O relatório HTML de cobertura solicitado pelo PDF está publicado em `docs/cobertura_html/index.html`; o resumo textual está em `docs/relatorio_cobertura_atual.md`.
- Os arquivos `sistema_01_pagina_inicial.png`, `sistema_02_caminho_feliz.png` e `sistema_03_previsualizacao.png` foram verificados no repositório.
- Após a rodada registrada, foram adicionadas mensagens explicativas aos `assert` de `tests/unit/test_validacao.py` e mensagens `match` aos cenários `pytest.raises`. Essas alterações preservam os cenários; a suíte unitária foi executada novamente em 02/12/2026, com **34 aprovados e cobertura total de 80%**. O relatório HTML também foi gerado e enviado ao GitHub.
