# Evidências dos testes de sistema

As capturas de tela abaixo são produzidas automaticamente pelo Playwright durante a execução de `tests/system/test_sistema.py`:

| Arquivo | Cenário |
|---|---|
| `sistema_01_pagina_inicial.png` | Página inicial, título e objetivo |
| `sistema_02_caminho_feliz.png` | Classificação exibida na tela |
| `sistema_03_previsualizacao.png` | Pré-visualização antes da remoção da imagem |

**Situação:** em 02/12/2026 os cinco testes de sistema foram aprovados no computador da equipe, mas as imagens PNG ainda não foram anexadas a esta pasta no GitHub.

Para gerar novamente:

1. Iniciar `python -m app.server` em um terminal, na raiz do projeto.
2. Em outro terminal executar `python -m pytest tests/system -v`.
3. Conferir os arquivos PNG nesta pasta, revisar se mostram o cenário correto e enviá-los ao GitHub.

As capturas dos testes que não geram PNG por padrão (arquivo inválido e limite de tamanho) podem ser registradas com prints da saída do terminal. Não afirmar que os arquivos já foram enviados enquanto não constarem no repositório.
