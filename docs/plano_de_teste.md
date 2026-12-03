# Plano de Teste — Projeto Metaforando

## 1. Identificação

- **Aplicação:** Metaforando, reconhecimento experimental de expressões faciais com PCA e SVM.
- **Disciplina:** Testes de Software, projeto integrado com IA e Data Science.
- **Plano:** versão 1.1, revisado em 02/12/2026.
- **Equipe:** Giovana, Marcos e Camila.
- **Código e evidências:** `app/`, `src/`, `modelos/`, `tests/` e `docs/`.

## 2. Objetivo

Verificar se a aplicação recebe imagens válidas, rejeita arquivos inadequados e apresenta o resultado da classificação sem interromper o funcionamento. A estratégia cobre funções isoladas, integração da API com os componentes de IA e utilização da interface no navegador.

## 3. Escopo e prioridades

| Prioridade | Itens a testar | Motivo |
|---|---|---|
| Alta | Validação de formatos, arquivos corrompidos, tamanho e resolução | Impedir entradas inválidas e erros de processamento |
| Alta | Endpoint `POST /api/predict` e inferência PCA → SVM | Garantir resposta compatível com a interface e o modelo |
| Alta | Seleção de imagem, resultado na tela e tratamento de erro | Principal fluxo do usuário |
| Média | Normalização, conversão para cinza, redimensionamento e duplicatas | Preparação correta para o modelo |
| Média | Tradução de classes, formatação e pré-visualização/remoção | Clareza do resultado e usabilidade |
| Baixa | Carregamento de título e descrição inicial | Informação e orientação na página |

**Fora do escopo:** treinar ou retreinar o modelo, medir sua acurácia estatística, confirmar emoções reais de pessoas e validar clinicamente resultados. Essas atividades pertencem à avaliação do modelo, não aos testes funcionais aqui executados. Também não foram feitos testes de carga e de segurança aprofundados.

## 4. Níveis e técnicas

| Nível | Ferramenta | Técnicas utilizadas | Arquivos |
|---|---|---|---|
| Unitário | pytest | AAA, partições de equivalência (PE), análise de valores limite (AVL), parametrização, exceções, fixtures e mock | `tests/unit/` |
| Integração | pytest + cliente de testes Flask | Entrada válida/inválida, resposta HTTP e propriedades da inferência com modelo real | `tests/integration/` |
| Sistema | pytest-playwright + Chromium | Caminho feliz, erro, borda, carregamento da página e interação no navegador | `tests/system/` |

O **mock** é usado apenas quando é necessário isolar componentes nos testes unitários ou na integração da API. Os dois testes em `test_modelo_real.py` usam o arquivo treinado de verdade. Playwright foi escolhido por automatizar cliques e envio de arquivos, oferecer esperas automáticas e permitir gerar screenshots pelo próprio teste.

## 5. Ambiente

- Sistema: Windows, VS Code, execução local.
- Python: **3.12.10**.
- Testes: pytest **9.2.0**, pytest-cov **7.1.0**, pytest-playwright **0.10.0**, pluggy **1.7.0**.
- Aplicação: Flask, NumPy, Pillow, OpenCV, joblib e scikit-learn (versão fixada em `requirements.txt`: **1.6.1**).
- Navegador: Chromium instalado com `python -m playwright install chromium`; versão exata não foi anotada.
- Dados: imagens sintéticas, casos parametrizados, arquivos inválidos e `modelos/svm_pipeline.joblib`; os testes não dependem de fotografia de uma pessoa real.
- Execução: `python -m pytest` a partir da raiz do repositório, com Python do ambiente `.venv`.

## 6. Critérios

**Entrada:** repositório com módulos `src/` e `app/` disponíveis; dependências instaladas; fixtures e arquivos de teste presentes; modelo treinado acessível para integração real; servidor Flask ativo para Playwright.

**Saída:** executar os mínimos do PDF (15 casos unitários em 4 funções, 3 de integração, 5 de sistema); alcançar cobertura total de pelo menos 70% de `src/`; registrar resultados e falhas; anexar evidências dos testes no navegador.

**Suspensão:** interromper a rodada se faltarem dependências, o modelo necessário não carregar ou o servidor estiver indisponível; resolver a condição e repetir os casos afetados. Falhas funcionais devem ser registradas, não apagadas ou ocultadas.

## 7. Riscos e mitigações

A **prioridade** considera a consequência para o usuário e a chance de o risco ocorrer.

| ID | Risco | Probabilidade | Impacto | Prioridade | Mitigação |
|---|---|---|---|---|---|
| R01 | Classificar arquivo inválido como se fosse imagem válida | Média | Alto | Alta | PE para formato/conteúdo e testes de arquivo corrompido |
| R02 | Falha ao carregar o modelo ou incompatibilidade PCA/SVM | Média | Alto | Alta | Teste com modelo treinado, validação de classe e resposta de erro |
| R03 | Limites de 5 MiB e 20 milhões de pixels não serem respeitados | Média | Alto | Alta | AVL com valores logo abaixo, no limite e acima |
| R04 | Imagem sem rosto produzir resultado interpretado como emoção verdadeira | Média | Alto | Alta | Aviso de resultado experimental; testar mensagem na interface |
| R05 | Testes do navegador ficarem instáveis ou servidor ficar fora do ar | Média | Médio | Média | Esperas do Playwright, URL local e execução com Flask ativo |
| R06 | Ambiente incompatível com scikit-learn | Média | Médio | Média | Usar Python 3.12 e instalação pelo `requirements.txt` |

## 8. Projeto dos casos de teste

### 8.1 Partições de equivalência (PE)

| Entrada | Partição válida | Partição inválida |
|---|---|---|
| Extensão | PNG, JPG, JPEG, WEBP, BMP | PDF, GIF ou nome sem extensão |
| Conteúdo | Arquivo com bytes | Arquivo vazio |
| Tamanho do arquivo | 1 a 5.242.880 bytes | 0 ou 5.242.881 bytes em diante |
| Resolução | 1 a 20.000.000 pixels, considerando arquivo de imagem íntegro | Acima de 20.000.000 pixels |
| Integridade | Arquivo reconhecido como imagem pelo Pillow | Dados corrompidos ou conteúdo que não é imagem |
| Pixels para normalização | Números de 0 a 255 | Valores menores que 0 ou maiores que 255 |
| Forma da imagem | Cinza 2D ou RGB/RGBA para conversão; 48 × 48 no resultado | Número inválido de canais |
| Classe da predição | Uma das classes informadas pelo modelo | Índice ou classe ausente no conjunto esperado |

Observação: ter **1 byte** atende apenas ao critério isolado de tamanho, não garante que o arquivo seja uma imagem válida.

### 8.2 Análise de valores limite (AVL)

O passo de tamanho é **1 byte**; **5 MiB = 5 × 1024 × 1024 = 5.242.880 bytes**. O passo de resolução é **1 pixel** no total de pixels. O passo dos pixels de imagem é **1 unidade inteira**.

| Condição | Abaixo | Exatamente no limite | Acima |
|---|---|---|---|
| Tamanho, limite superior | 5.242.879: válido | 5.242.880: válido | 5.242.881: inválido |
| Resolução, limite superior | 19.999.999: válido | 20.000.000: válido | 20.000.001: inválido |
| Valor de pixel, limite inferior | −1: inválido | 0: válido | 1: válido |
| Valor de pixel, limite superior | 254: válido | 255: válido | 256: inválido |

No tamanho, os testes unitários verificam entrada comum, vazia e acima do máximo, enquanto o teste de sistema verifica exatamente o limite e 1 byte acima. Na resolução, o teste unitário verifica 100×100, 5.000×4.000 (limite) e 5.001×4.000 (acima); **não foi executado um caso separado de 19.999.999 pixels**. Os valores listados no quadro incluem casos planejados, não necessariamente todos executados individualmente.

### 8.3 Tabela de casos principais

A tabela identifica casos representativos da suíte automatizada; funções parametrizadas geram mais de um caso coletado pelo pytest. Os 43 casos coletados são o resultado total das três suítes, não o número de linhas desta tabela.

| ID | Nível | Técnica | Entrada / cenário | Resultado esperado | Prioridade | Situação em 02/12 |
|---|---|---|---|---|---|---|
| CT01 | Unitário | PE | PNG/JPG/JPEG/WEBP/BMP e PDF/GIF/sem extensão | Aceitar extensões listadas e rejeitar demais | Alta | Aprovado |
| CT02 | Unitário | PE | Conteúdo preenchido e vazio | Distinguir arquivo com bytes de vazio | Alta | Aprovado |
| CT03 | Unitário | AVL | Arquivo de 1 KB, vazio e >5 MiB | Rejeitar vazio e excedente | Alta | Aprovado |
| CT04 | Unitário | AVL | 100×100, 5000×4000 e 5001×4000 | Validar limite de 20 milhões de pixels | Alta | Aprovado |
| CT05 | Unitário | PE | PNG íntegro e dados corrompidos | Validar integridade | Alta | Aprovado |
| CT06 | Unitário | Exceção | Extensão PDF e PNG corrompido | Lançar `ValueError` | Alta | Aprovado |
| CT07 | Unitário | AVL | Pixels 0 e 255; −1 e 256 | Normalizar válidos e rejeitar inválidos | Média | Aprovado |
| CT08 | Unitário | PE | Imagens 10×10, 48×48 e 100×60 | Redimensionar para 48×48 | Média | Aprovado |
| CT09 | Unitário | PE | RGB e arranjo de dois canais | Converter RGB; rejeitar dois canais | Média | Aprovado |
| CT10 | Unitário | PE | Lote de imagens repetidas e rótulos conflitantes | Remover duplicatas/conflitos | Média | Aprovado |
| CT11 | Unitário | PE | Caminho inexistente, índice inválido e classes traduzidas | Gerar erro ou texto esperado | Média | Aprovado |
| CT12 | Unitário | AVL | Percentuais 0, 0,873 e 1 | Mostrar 0,0%, 87,3% e 100,0% | Média | Aprovado |
| CT13 | Unitário | Mock | PCA e SVM simulados | Obter classe esperada sem modelo real | Alta | Aprovado |
| CT14 | Integração | PE | Imagem PNG válida para API Flask | HTTP 200 e JSON esperado | Alta | Aprovado |
| CT15 | Integração | PE | Conteúdo corrompido na API Flask | HTTP 400 | Alta | Aprovado |
| CT16 | Integração | Propriedade | Entrada normalizada no PCA/SVM real | Exatamente uma classe pertencente ao modelo | Alta | Aprovado |
| CT17 | Integração | Propriedade | Repetição da mesma entrada no modelo real | Mesmo resultado; probabilidades conferidas se disponíveis | Alta | Aprovado |
| CT18 | Sistema | Interface | Carregar página inicial | Título e objetivo visíveis | Média | Aprovado |
| CT19 | Sistema | Caminho feliz | Selecionar PNG e clicar em analisar | Classificação exibida | Alta | Aprovado |
| CT20 | Sistema | PE inválida | Selecionar arquivo TXT | Erro sem pré-visualização | Alta | Aprovado |
| CT21 | Sistema | AVL | PNG com 5 MiB e com 5 MiB + 1 byte | Aceitar limite; rejeitar excedente | Alta | Aprovado |
| CT22 | Sistema | Interface | Selecionar e remover imagem | Prévia some e botão desabilita | Média | Aprovado |

**Resultados obtidos e observações:** a rodada completa e os cinco cenários do navegador constam em `docs/registro_execucao.md`. Evidências de interface: `docs/evidencias/`. Não houve falhas na rodada reportada.

## 9. Cronograma e responsáveis

| Etapa | Entrega | Responsável | Situação |
|---|---|---|---|
| 1 | Pré-processamento, fixtures, cobertura e base documental | Giovana | Implementado |
| 2 | Validação de arquivo, casos de erro, borda e testes associados | Marcos | Implementado |
| 3 | Predição, mock, integração real e interface automatizada | Camila | Implementado |
| 4 | Execução unitária, integração e Playwright no Windows | Equipe | 43/43 aprovados em 02/12/2026 |
| 5 | Registro de resultados, cobertura, evidências e defeitos | Equipe | Registrado; documentação revisada |
| 6 | Slides e demonstração | Equipe | Pendente |

## 10. Execução, defeitos e limitações

- **Unitários:** 34 aprovados, **80% de cobertura geral** dos módulos `src/`; o arquivo `src/predicao.py` isoladamente teve 65%.
- **Integração:** 4 aprovados, incluindo modelo PCA + SVM treinado.
- **Sistema:** 5 aprovados no Chromium; 1 aviso de depreciação do plugin/pytest, sem falha.
- **Evidências:** três PNGs do Playwright no GitHub. O relatório numérico de cobertura está em `docs/relatorio_cobertura_atual.md`.
- **Defeitos:** os ajustes conhecidos estão em `docs/registro_defeitos.md`; nenhum teste falhou na rodada reportada.
- **Limitações:** o PNG sintético do caminho feliz valida o fluxo técnico, não a correção científica da expressão prevista. O modelo não faz diagnóstico nem determina emoções reais.
- **Validação após a revisão:** os testes unitários foram executados novamente em 02/12/2026, com 34 aprovações e 80% de cobertura; o relatório HTML foi gerado e publicado no GitHub. Os resultados de integração e de sistema são os da rodada registrada anteriormente, pois suas implementações não foram alteradas.

## 11. Ambiguidades resolvidas

- **MB:** interpretado na implementação como 5 MiB (5.242.880 bytes).
- **Resolução:** máximo de 20 milhões de pixels, usando largura × altura.
- **Dimensões:** imagens com dimensões diversas são aceitas e redimensionadas para 48×48 no pipeline.
- **Formatos:** PNG, JPG, JPEG, WEBP e BMP; imagens apenas com extensão válida não são suficientes: o arquivo precisa estar íntegro.
- **Rosto ausente:** a aplicação pode classificar a imagem inteira, sinalizando que nenhum rosto foi detectado e alertando que o resultado é experimental.
- **Probabilidade do SVM:** só é verificada se o modelo treinado oferece `predict_proba`; não é inventada quando indisponível.
