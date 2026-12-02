# Testes de predição, integração e sistema

## Arquivos entregues
- `src/predicao.py`: carrega o arquivo `modelos/svm_pipeline.joblib`, realiza inferência usando PCA + SVM, resolve índices/classes, traduz expressões e formata percentuais quando uma probabilidade real é fornecida.
- `tests/unit/test_predicao.py`: cinco funções de testes unitários com AAA, `pytest.mark.parametrize`, `pytest.raises` e `Mock` (sete casos coletados devido à parametrização).
- `tests/integration/test_modelo_real.py`: dois testes usando o arquivo treinado e a cadeia PCA → SVM, com validação da classe e do determinismo.
- `tests/system/test_sistema.py`: três cenários Playwright (página inicial, classificação real e pré-visualização/remoção), cada um salvando evidência em `docs/evidencias/`.

## Executar no Windows (PowerShell), a partir da raiz do repositório

Instalar as dependências:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m playwright install chromium
```

Unitários:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/unit/test_predicao.py -v
```

Integração, **com o modelo treinado presente**:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/integration/test_modelo_real.py -v
```

Testes de sistema: manter o Flask aberto em um terminal:

```powershell
.\.venv\Scripts\python.exe -m app.server
```

Em outro terminal:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/system/test_sistema.py -v
```

As capturas aparecem em `docs/evidencias/`. Se algum teste falhar, registrar o defeito em `docs/` em vez de excluir o teste.

## Cobertura

Para medir apenas o módulo de predição:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/unit/test_predicao.py -v --cov=src.predicao --cov-report=term-missing
```

**Atenção:** o relatório de 93% que já existe no projeto mede o módulo de pré-processamento; não comprova a cobertura de predição.

## Nota sobre probabilidades

A versão atual da API `app/server.py` devolve `classe`, `expressao`, `rosto_detectado` e `aviso`. Não devolve probabilidades. A existência de `predict_proba` depende de como o SVM foi treinado. Por isso o teste de integração valida probabilidades entre 0 e 1 e soma próxima de 1 **somente quando o SVM real disponibiliza probabilidades**. Em caso contrário, valida classe e determinismo, sem fabricar resultados.

## Registro de execução (02/12/2026)

| Conjunto | Resultado confirmado | Observação |
|---|---|---|
| Testes unitários de predição | Aprovados na suíte total de 34 casos | Inclui casos parametrizados e mock |
| Integração com o modelo treinado | 2 testes aprovados | Suíte total de integração: 4 |
| Sistema Playwright | 3 testes aprovados neste arquivo | Suíte total de sistema: 5 |

Foram aprovados **43 casos** nas três suítes e atingida cobertura geral de **80%** em `src/`. Os PNGs foram publicados em `docs/evidencias/`. Consulte o detalhamento e as observações em `docs/registro_execucao.md`.

A revisão posterior das mensagens de `assert` nos testes de validação requer uma nova execução para confirmar a versão atual.
