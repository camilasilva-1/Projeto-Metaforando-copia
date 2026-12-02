// Integração da interface original com a API SVM.
const imageInput = document.getElementById('imageInput');
const previewContainer = document.getElementById('previewContainer');
const imagePreview = document.getElementById('imagePreview');
const dropZone = document.getElementById('dropZone');
const removeImage = document.getElementById('removeImage');
const resultBox = document.getElementById('resultBox');
const predictButton = document.getElementById('predictButton');

let selectedFile = null;

function showResult(message) {
    resultBox.textContent = message;
}

function validarImagem(file) {
    if (!file || !file.type.startsWith('image/')) {
        showResult('Selecione um arquivo de imagem válido.');
        return false;
    }
    if (file.size > 5 * 1024 * 1024) {
        showResult('Imagem muito grande. O limite é 5 MB.');
        return false;
    }
    return true;
}

function selecionarImagem(file) {
    if (!validarImagem(file)) {
        selectedFile = null;
        imageInput.value = '';
        imagePreview.src = '';
        previewContainer.style.display = 'block';
        predictButton.disabled = true;
        return;
    }
    selectedFile = file;
    const reader = new FileReader();
    reader.onload = event => {
        imagePreview.src = event.target.result;
        previewContainer.style.display = 'block';
        showResult('Imagem pronta para analisar.');
        predictButton.disabled = false;
    };
    reader.readAsDataURL(file);
}

imageInput.addEventListener('change', event => {
    const file = event.target.files[0];
    if (file) selecionarImagem(file);
    else imageInput.value = '';
});

dropZone.addEventListener('dragover', event => event.preventDefault());
dropZone.addEventListener('dragenter', () => dropZone.classList.add('drag-active'));
dropZone.addEventListener('dragleave', () => dropZone.classList.remove('drag-active'));
dropZone.addEventListener('drop', event => {
    event.preventDefault();
    dropZone.classList.remove('drag-active');
    const file = event.dataTransfer.files[0];
    if (file) selecionarImagem(file);
});

removeImage.addEventListener('click', () => {
    selectedFile = null;
    imageInput.value = '';
    imagePreview.src = '';
    previewContainer.style.display = 'none';
    predictButton.disabled = true;
    showResult('');
});

predictButton.addEventListener('click', async () => {
    if (!selectedFile) return;
    const formData = new FormData();
    formData.append('image', selectedFile);
    predictButton.disabled = true;
    showResult('Analisando imagem com o SVM...');
    try {
        const response = await fetch('/api/predict', { method: 'POST', body: formData });
        const data = await response.json();
        if (!response.ok) throw new Error(data.erro || 'Falha ao analisar a imagem.');
        showResult('Expressão prevista: ' + data.expressao + ' (' + data.classe + '). ' + (data.rosto_detectado ? 'Rosto detectado e recortado. ' : 'Atenção: rosto não detectado; imagem inteira analisada. ') + data.aviso);
    } catch (error) {
        showResult('Não foi possível classificar: ' + error.message);
    } finally {
        predictButton.disabled = !selectedFile;
    }
});
