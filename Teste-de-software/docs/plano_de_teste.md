# Plano de Teste – Módulo de Pré-processamento

## 1. Identificação
* **Projeto:** Projeto Integrado – Reconhecimento de Expressões Faciais
* **Responsabilidade:** Pré-processamento, repositório base, cobertura de testes e documentação de qualidade
* **Módulo sob responsabilidade:** `src/preprocessamento.py`
* **Suíte de testes:** `tests/unit/test_preprocessamento.py` e `tests/conftest.py`
* **Data / Versão:** Dezembro de 2026 — v1.0

## 2. Objetivo
Validar as funções de pré-processamento extraídas do notebook (`para_cinza`, `redimensionar`, `normalizar`, `remover_duplicatas` e `preparar_imagem`), garantindo que as imagens de entrada sejam convertidas corretamente para escala de cinza, redimensionadas para `48×48`, normalizadas na faixa `[0.0, 1.0]` (`float32`), tenham duplicatas e conflitos de rótulos tratados conforme especificado e lancem `ValueError` diante de entradas inválidas.

## 3. Escopo e Fora do Escopo

### 3.1 No escopo
* Testes unitários das funções de `src/preprocessamento.py`.
* Fixtures sintéticas em NumPy definidas em `tests/conftest.py`.
* Configuração de execução (`pytest.ini`), dependências (`requirements.txt`) e documentação base (`README.md`).
* Medição de cobertura de código (`pytest --cov=src`) e registro de defeitos em `docs/`.

### 3.2 Fora do escopo
* Treinamento, avaliação de acurácia ou pesos do modelo de IA em `modelos/`.
* Testes de integração entre módulos e testes de sistema/E2E da aplicação em `app/`, sob responsabilidade dos demais integrantes da equipe.
* Coleta ou rotulagem manual de novos conjuntos de imagens.

## 4. Níveis e Técnicas de Teste
* **Nível de Teste:** Teste Unitário (execução isolada das funções de pré-processamento com dados sintéticos em memória, seguindo o padrão AAA — *Arrange, Act, Assert*).
* **Técnicas Aplicadas:**
  * **Particionamento de Equivalência (PE):** formatos de imagem menores, iguais e maiores que `48×48`; entradas em 2D (cinza) e 3D (RGB/RGBA); lotes contendo duplicatas com mesmo rótulo, duplicatas com rótulos conflitantes e imagens únicas.
  * **Análise do Valor Limite (AVL):** pixels nos limites válidos (`0` e `255`) e imediatamente fora da faixa permitida (`-1` e `256`).
  * **Teste de Exceção / Entradas Inválidas:** validação de lançamento de `ValueError` para arrays vazios, pixels fora do intervalo `0–255`, dimensões incompatíveis em `redimensionar` e canais inválidos em `para_cinza`.
  * **Análise de Cobertura de Instruções:** verificação de linhas executadas e linhas descobertas via `pytest --cov=src --cov-report=term-missing`.

## 5. Ambiente de Teste
* **Sistema Operacional:** Windows (ambiente local da equipe)
* **Linguagem:** Python 3.11
* **Frameworks e Bibliotecas:** `pytest`, `pytest-cov`, `numpy` e `pillow`
* **Dados de Teste:** Imagens sintéticas geradas em memória via NumPy nas fixtures (`imagem_cinza`, `imagem_rgb`, `lote_com_duplicatas`) e casos parametrizados, sem dependência de datasets externos.

## 6. Riscos e Mitigações
| ID | Risco | Probabilidade | Impacto | Mitigação |
| :--- | :--- | :--- | :--- | :--- |
| **R-01** | Divergência entre a lógica do notebook original e as funções extraídas em `src/preprocessamento.py` | Média | Alto | Revisar o notebook com a equipe e validar a ordem das etapas do pipeline (`para_cinza` → `redimensionar` → `normalizar`) e a regra de conflito de rótulos. |
| **R-02** | Erro de importação do pacote `src` ou comando `pytest` não reconhecido no ambiente | Baixa | Médio | Configurar `pythonpath = .` no `pytest.ini`, listar dependências no `requirements.txt` e padronizar a execução via `python -m pytest`. |
| **R-03** | Entradas extremas não previstas (como listas vazias ou tamanhos distintos entre `imagens` e `rotulos` em `remover_duplicatas`) | Média | Médio | Cobrir casos de borda nos testes unitários e revisar o comportamento antes da integração com o restante do projeto. |
| **R-04** | Testes não determinísticos ao gerar imagens sintéticas aleatórias | Baixa | Médio | Utilizar gerador com seed fixa (`np.random.default_rng(0)`) nas fixtures do `conftest.py`. |

## 7. Cronograma
| Etapa | Atividade | Status |
| :--- | :--- | :--- |
| **1** | Extração do código de pré-processamento do notebook para `src/preprocessamento.py` | Concluído |
| **2** | Estruturação do repositório, `pytest.ini`, `requirements.txt` e `README.md` | Concluído |
| **3** | Implementação das fixtures (`tests/conftest.py`) e testes unitários (`tests/unit/test_preprocessamento.py`) | Concluído |
| **4** | Execução da suíte com `pytest --cov=src` (93% de cobertura atingida) e registro do relatório | Concluído |
| **5** | Documentação do Plano de Teste, Registro de Defeitos e envio final para o GitHub | Em andamento |