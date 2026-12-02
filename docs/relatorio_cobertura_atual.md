# Cobertura atual dos testes unitários — 02/12/2026

Execução no Windows, Python 3.12.10:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/unit -v --cov=src --cov-report=term-missing
```

| Arquivo | Stmts | Miss | Cover | Linhas não cobertas |
|---|---:|---:|---:|---|
| `src/__init__.py` | 0 | 0 | 100% | — |
| `src/predicao.py` | 48 | 17 | 65% | 25–30, 39, 42, 50, 58, 60, 68–75 |
| `src/preprocessamento.py` | 41 | 3 | 93% | 15, 27, 37 |
| `src/validacao.py` | 58 | 9 | 84% | 20, 31, 44, 63, 83, 86, 91–94 |
| **TOTAL** | **147** | **29** | **80%** | |

**Resultado:** 34 passed in 2.78s. A meta mínima de 70% para os módulos de `src/` foi atingida.

*Valores transcritos da execução exibida no terminal em 02/12/2026. O arquivo `relatorio_cobertura.txt` permanece como registro histórico do módulo de pré-processamento.*
