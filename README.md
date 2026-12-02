# Metaforando | Reconhecimento de expressões faciais

Projeto acadêmico de IA e Data Science. Esta é uma evolução do [frontend original do grupo](https://github.com/Gioh-jpg/Projeto-Metaforando), preservando sua interface e adicionando uma API Flask para classificar imagens com o modelo SVM escolhido na comparação de K-NN, SVM e MLP.

## O que a aplicação faz

1. A pessoa envia uma foto pela interface HTML/CSS/JavaScript.
2. O backend valida o arquivo, detecta e recorta o maior rosto com OpenCV (quando encontrado), converte para tons de cinza, redimensiona para **48 × 48** e normaliza os pixels para **0 a 1**. Sem rosto detectado, a imagem inteira é utilizada e o site avisa dessa limitação.
3. O PCA salvo transforma os 2.304 pixels em 100 componentes.
4. O SVM RBF (`C=10`, `gamma=0.01`) prevê uma das sete classes: angry, disgust, fear, happy, neutral, sad, surprise.
5. A página mostra a classe prevista em português.

**Importante:** o sistema reconhece padrões de expressão facial de forma experimental. Não identifica com segurança emoções reais nem realiza diagnóstico de saúde mental.

## Executar no Windows ou em outra máquina

Recomendado **Python 3.12** (compatível com o scikit-learn 1.6.1 utilizado no arquivo salvo) e o arquivo treinado `svm_pipeline.joblib` criado no Google Colab.

1. Baixe o repositório ou clone pelo Git.
2. Coloque **seu** `svm_pipeline.joblib` em `backend/modelo/svm_pipeline.joblib` (já incluído no repositório pelo grupo).
3. No terminal, na pasta raiz do projeto, execute:

```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install -r backend/requirements.txt
python backend/app.py
```

4. Abra **http://127.0.0.1:5000** no navegador. Não abra o `index.html` diretamente, pois a interface precisa da API Flask.

Em Linux/macOS, ative com `source .venv/bin/activate`. Se o arquivo de modelo não for encontrado, o site abre, mas a previsão retorna indisponível.

## Estrutura

- `index.html`, `style.css`, `script.js`, `grafico.png`: site original, com integração no formulário de upload.
- `backend/app.py`: API Flask, pré-processamento e inferência.
- `backend/modelo/`: pasta onde o modelo treinado deve ser armazenado localmente.

## Resultados experimentais já relatados pelo grupo

| Modelo | Acurácia de teste | F1 macro |
| --- | ---: | ---: |
| K-NN | 36,54% | 36,72% |
| SVM | 45,85% | 45,58% |
| MLP | 36,79% | 24,79% |

Esses valores são resultados relatados nas etapas experimentais; a integração com o modelo real foi executada no navegador e retornou previsões. O primeiro teste visual apresentou erros de classe, motivando o recorte automático do rosto. A versão atualizada ainda precisa ser executada novamente no navegador; os testes formais serão definidos conforme os critérios da atividade.

## Créditos

Projeto desenvolvido por Giovana, Marcos e Camila (2026). O histórico do frontend original foi preservado por meio de fork.

## Publicar o modelo treinado neste repositório

O arquivo `svm_pipeline.joblib` foi produzido no Colab pela equipe (aprox. 14 MB). Para disponibilizar o aplicativo já com o modelo, abra a pasta `backend/modelo` na aba **Code** do GitHub, clique em **Add file → Upload files**, selecione `svm_pipeline.joblib` e confirme **Commit changes** na `main`. O limite de upload pelo navegador do GitHub comporta esse arquivo. Após isso, qualquer pessoa que clonar o repositório terá também o modelo treinado. Nunca substitua esse arquivo por um modelo de fonte desconhecida.

## Estado da entrega

A MLP (Modelo 3) foi treinada e avaliada separadamente; o SVM foi escolhido para integração por apresentar melhores métricas na comparação da equipe. A API e o frontend foram conectados. A versão inicial foi executada e retornou previsões; após o ajuste de detecção facial, é necessário repetir a validação no navegador. Os testes formais seguem os critérios da atividade.

## Diagnóstico de classificações incorretas

O modelo foi treinado com imagens de rosto em tons de cinza de 48×48 pixels. Antes, o backend reduzia a fotografia inteira, incluindo cenário e roupa, o que prejudicava o reconhecimento. A versão atual tenta detectar e recortar o rosto com OpenCV, antes da normalização e do PCA. Nos exemplos de inspeção, o recorte alterou as previsões e melhorou duas de três imagens; isso **não prova** melhora geral da acurácia. O modelo permanece limitado aos resultados da avaliação original e pode errar mesmo com um rosto detectado. Não foi feito novo treinamento nem introduzida nova suíte de testes.
