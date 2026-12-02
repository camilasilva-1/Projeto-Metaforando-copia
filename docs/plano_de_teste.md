# Plano de Teste – Projeto Integrado de Testes de Software

> Este documento reúne as seções de pré-processamento e validação. Os resultados atuais e consolidados dos três níveis de teste estão em `docs/registro_execucao.md` (02/12/2026). Números de execuções anteriores são históricos.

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

---

# Complemento: validação, casos de teste e critérios

# Plano de Testes – Projeto Metaforando

## 1. Partições de Equivalência

As partições de equivalência foram definidas para dividir as entradas do sistema em grupos válidos e inválidos, considerando as regras de validação de imagens.

| Validação | Partição válida | Partição inválida |
|---|---|---|
| Formato | PNG, JPG, JPEG, WEBP e BMP | PDF, GIF ou sem extensão |
| Conteúdo | Arquivo com dados | Arquivo vazio |
| Tamanho | Maior que 0 e até 5 MB | Vazio ou maior que 5 MB |
| Resolução | Até 20 milhões de pixels | Acima de 20 milhões |
| Integridade | Imagem íntegra | Imagem corrompida ou conteúdo que não é imagem |

## 2. Análise de Valores Limite

Foram definidos valores próximos aos limites das validações para verificar se o sistema aceita os valores permitidos e rejeita aqueles que ultrapassam os limites estabelecidos.

### 2.1 Tamanho do arquivo

| Valor | Resultado esperado |
|---|---|
| 0 bytes | Inválido |
| 1 byte | Válido |
| 5 MB - 1 byte | Válido |
| 5 MB | Válido |
| 5 MB + 1 byte | Inválido |

### 2.2 Resolução da imagem

| Resolução | Resultado esperado |
|---|---|
| 19.999.999 pixels | Válida |
| 20.000.000 pixels | Válida |
| 20.000.001 pixels | Inválida |

**Observação:** os limites de resolução foram definidos no planejamento e os testes unitários verificaram uma imagem dentro do limite, uma imagem com exatamente 20 milhões de pixels e outra acima desse valor.

## 3. Tabela de Casos de Teste

| ID | Cenário | Entrada | Resultado esperado | Resultado obtido |
|---|---|---|---|---|
| CT01 | Formato permitido | PNG, JPG, JPEG, WEBP e BMP | Aceitar | Aprovado |
| CT02 | Formato não permitido | PDF, GIF ou sem extensão | Rejeitar | Aprovado |
| CT03 | Arquivo com conteúdo | Arquivo preenchido | Aceitar | Aprovado |
| CT04 | Arquivo vazio | Arquivo sem conteúdo | Rejeitar | Aprovado |
| CT05 | Tamanho permitido | Arquivo de até 5 MB | Aceitar | Aprovado |
| CT06 | Tamanho excedido | Arquivo acima de 5 MB | Rejeitar | Aprovado |
| CT07 | Resolução permitida | Até 20 milhões de pixels | Aceitar | Aprovado |
| CT08 | Resolução excedida | Acima de 20 milhões de pixels | Rejeitar | Aprovado |
| CT09 | Imagem íntegra | Imagem PNG válida | Aceitar | Aprovado |
| CT10 | Imagem corrompida | Arquivo com conteúdo inválido | Rejeitar | Aprovado |
| CT11 | Limite de tamanho | Arquivo com exatamente 5 MB | Aceitar | Aprovado |
| CT12 | Limite de resolução | Imagem com 20 milhões de pixels | Aceitar | Aprovado |

### 3.1 Testes de Integração

Foram realizados dois testes para verificar o funcionamento do pipeline de processamento de imagens:

- Envio de uma imagem válida, verificando o processamento e o retorno da expressão identificada.
- Envio de uma imagem corrompida, verificando se a aplicação rejeita o arquivo e retorna o código de erro esperado.

**Resultado:** 2 testes aprovados.

### 3.2 Testes de Sistema

Foram realizados dois testes utilizando Playwright para verificar o comportamento da aplicação pela interface:

- Envio de um arquivo que não é uma imagem, verificando a exibição da mensagem de erro, a limpeza do campo de seleção e a ausência de pré-visualização.
- Envio de uma imagem com exatamente 5 MB e outra com 5 MB + 1 byte, verificando a aceitação do limite e a rejeição do arquivo excedente.

**Resultado:** 2 testes aprovados.

## 4. Critérios de Teste

### 4.1 Critérios de Entrada

- Código de validação implementado.
- Ambiente Python configurado.
- Bibliotecas necessárias instaladas.
- Arquivos de teste disponíveis.
- Aplicação pronta para execução dos testes.

### 4.2 Critérios de Saída

- Todos os testes planejados executados.
- Resultados obtidos de acordo com o esperado.
- Casos inválidos rejeitados corretamente.
- Nenhum erro crítico identificado durante a execução.
- Resultados documentados.

### 4.3 Critérios de Suspensão

- Falha na configuração do ambiente de testes.
- Ausência de bibliotecas necessárias.
- Erros que impeçam a execução dos testes.
- Indisponibilidade da aplicação durante os testes de integração ou sistema.

## 5. Ambiguidades dos Requisitos

Durante a análise dos requisitos, foram identificados alguns pontos que precisaram de interpretação:

- **Tamanho incorreto:** foi considerado o limite máximo de 5 MB para o tamanho do arquivo.
- **Resolução máxima:** foi adotado o limite de 20 milhões de pixels por imagem.
- **Dimensões da imagem:** imagens com dimensões diferentes de 48×48 pixels também são aceitas, pois o sistema realiza o redimensionamento durante o processamento.
- **Formatos aceitos:** foram considerados os formatos PNG, JPG, JPEG, WEBP e BMP, conforme a implementação existente no backend.

## 6. Resultado Geral da Execução (02/12/2026)

Os três níveis foram executados separadamente com pytest no VS Code, conforme `docs/registro_execucao.md`.

| Categoria | Testes executados | Resultado |
|---|---:|---|
| Testes unitários | 34 | 34 aprovados |
| Testes de integração | 4 | 4 aprovados |
| Testes de sistema | 5 | 5 aprovados |
| **Total** | **43** | **43 aprovados** |

A cobertura total de `src/` foi 80%, superando a meta de 70%. Os testes de sistema apresentaram 1 aviso de compatibilidade futura do pytest/plugin Playwright, sem falhas. As capturas PNG precisam ser enviadas à pasta `docs/evidencias/`.

## Responsáveis

- Gi: pré-processamento, repositório e cobertura.
- Marcos: validação, critérios, casos de erro e de borda.
- Camila: predição, integração com o modelo real e testes de sistema.

Os resultados antigos aqui registrados são históricos. A execução consolidada deve ser registrada no documento próprio.
