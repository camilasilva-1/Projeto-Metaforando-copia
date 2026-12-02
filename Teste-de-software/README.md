# Projeto Integrado – Reconhecimento de Expressões Faciais

Aplicação de IA (classificação de expressões faciais) + projeto de testes de software.

## Instalação
```bash
python -m venv .venv
source .venv/bin/activate        # no Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Como rodar os testes
```bash
# Unitários (com cobertura)
pytest tests/unit -v --cov=src --cov-report=term-missing

# Integração
pytest tests/integration -v

# Sistema (com a aplicação rodando localmente)
pytest tests/system -v
```

## Estrutura
- `src/`: funções extraídas do notebook (pré-processamento, validação, predição)
- `tests/`: testes unitários, de integração e de sistema
- `docs/`: plano de teste, registro de execução, defeitos e evidências
- `modelos/`: modelo treinado
- `app/`: front-end da aplicação
