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

## 6. Resultado Geral da Execução

Os testes foram executados em conjunto utilizando pytest, abrangendo as validações unitárias, os testes de integração e os testes de sistema com Playwright.

| Categoria | Quantidade de testes | Resultado |
|---|---:|---|
| Testes unitários | 15 | 15 aprovados |
| Testes de integração | 2 | 2 aprovados |
| Testes de sistema | 2 | 2 aprovados |
| **Total** | **19** | **19 aprovados** |

A execução geral foi concluída com sucesso, sem falhas nos testes. Foi apresentado apenas um aviso de compatibilidade futura relacionado ao plugin Playwright, que não interferiu nos resultados.