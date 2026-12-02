# Evidências dos testes de sistema

**Situação em 02/12/2026:** os 5 testes de sistema passaram e os três PNGs abaixo foram confirmados no GitHub.

| Arquivo | O que mostra |
|---|---|
| `sistema_01_pagina_inicial.png` | Página inicial e identificação da aplicação |
| `sistema_02_caminho_feliz.png` | Interface com a classificação retornada pelo modelo |
| `sistema_03_previsualizacao.png` | Imagem sintética selecionada antes da remoção |

Os arquivos são screenshots criados pelo próprio teste Playwright. A imagem sintética bege serve para testar a interface e **não representa a detecção correta de uma expressão facial real**.

Os outros dois testes automatizados verificam arquivo inválido e o limite de tamanho; ambos foram aprovados e estão registrados na saída do pytest.

Para reproduzir, na raiz do repositório, abra um terminal com:

```powershell
.\.venv\Scripts\python.exe -m app.server
```

E outro terminal com:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/system -v
```

Resultado detalhado: `docs/registro_execucao.md`.
