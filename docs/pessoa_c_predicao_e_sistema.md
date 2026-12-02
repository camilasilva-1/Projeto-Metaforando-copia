# Pessoa C (Camila) — Predição, integração e sistema

## Arquivos entregues
- `backend/src/predicao.py`: carrega o arquivo `backend/modelo/svm_pipeline.joblib`, realiza inferência usando PCA + SVM, resolve índices/classes, traduz expressões e formata percentuais quando uma probabilidade real é fornecida.
- `backend/tests/test_predicao.py`: cinco funções de testes unitários com AAA, `pytest.mark.parametrize`, `pytest.raises` e `Mock` (sete casos coletados devido à parametrização).
- `backend/tests/test_integracao_modelo_real.py`: dois testes usando o arquivo treinado e a cadeia PCA → SVM, com validação da classe e do determinismo.
- `tests/test_sistema_camis.py`: três cenários Playwright (página inicial, classificação real e pré-visualização/remoção), cada um salvando evidência em `docs/evidencias/`.

## Executar no Windows (PowerShell), a partir da raiz do repositório

Instalar as dependências:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-testes.txt
.\.venv\Scripts\python.exe -m playwright install chromium
```

Unitários (Pessoa C):

```powershell
.\.venv\Scripts\python.exe -m pytest backend/tests/test_predicao.py -v
```

Integração (Pessoa C), **com o modelo treinado presente**:

```powershell
.\.venv\Scripts\python.exe -m pytest backend/tests/test_integracao_modelo_real.py -v
```

Testes de sistema: manter o Flask aberto em um terminal:

```powershell
.\.venv\Scripts\python.exe backend/app.py
```

Em outro terminal:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/test_sistema_camis.py -v
```

As capturas aparecem em `docs/evidencias/`. Se algum teste falhar, registrar o defeito em `docs/` em vez de excluir o teste.

## Cobertura

Para medir apenas o módulo de predição:

```powershell
.\.venv\Scripts\python.exe -m pytest backend/tests/test_predicao.py -v --cov=src.predicao --cov-report=term-missing
```

**Atenção:** o relatório de 93% que já existe no projeto mede o módulo de pré-processamento de Gi; não comprova a cobertura de predição.

## Nota sobre probabilidades

A versão atual da API `backend/app.py` devolve `classe`, `expressao`, `rosto_detectado` e `aviso`. Não devolve probabilidades. A existência de `predict_proba` depende de como o SVM foi treinado. Por isso o teste de integração valida probabilidades entre 0 e 1 e soma próxima de 1 **somente quando o SVM real disponibiliza probabilidades**. Em caso contrário, valida classe e determinismo, sem fabricar resultados.

## Registro de execução da Pessoa C

| Categoria | Esperado | Executado | Resultado | Evidência |
|---|---:|---|---|---|
| Unitários | 5 funções / 7 casos coletáveis | Pendente | Pendente | Saída do pytest |
| Integração real | 2 | Pendente | Pendente | Saída do pytest |
| Sistema Playwright | 3 | Pendente | Pendente | docs/evidencias/ |

Este documento registra implementação enviada ao GitHub, **não testes executados**. Atualizar a tabela com o resultado real antes da entrega.
