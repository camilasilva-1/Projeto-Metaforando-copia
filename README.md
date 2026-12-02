# Metaforando

Aplicação acadêmica de reconhecimento de expressões faciais. Envie uma imagem e veja a classificação feita pelo **SVM**, modelo escolhido após a comparação com K-NN e MLP.

## Como executar (Windows)

**Requisito:** Python **3.12** instalado.

1. Clique em **Code → Download ZIP**, extraia a pasta e abra no VS Code.
2. Abra o terminal **PowerShell** na pasta principal do projeto.
3. Execute os comandos abaixo, em ordem:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r backend/requirements.txt
.\.venv\Scripts\python.exe backend/app.py
```

4. Acesse **http://127.0.0.1:5000** no navegador.
5. Escolha uma foto de rosto e clique em **Analisar com SVM**.

**Importante:** mantenha o terminal aberto enquanto usa o site. Para encerrar, pressione **Ctrl + C**. Não abra o `index.html` diretamente: o site precisa do backend Python.

## Arquivos principais

- `index.html`, `style.css` e `script.js`: interface do site.
- `backend/app.py`: recebe e prepara imagens para o classificador.
- `backend/modelo/svm_pipeline.joblib`: SVM e PCA já treinados, incluídos no repositório.
- `backend/requirements.txt`: bibliotecas Python necessárias.

O sistema é experimental e pode errar classificações. Não identifica emoções reais nem realiza diagnósticos de saúde.

**Equipe:** Giovana, Marcos e Camila (2026). Projeto baseado no frontend original do grupo.
