# Registro de Defeitos – Módulo de Pré-processamento

* **Projeto:** Projeto Integrado – Reconhecimento de Expressões Faciais
* **Módulo:** `src/preprocessamento.py`
* **Responsabilidade:** Pré-processamento, repositório e cobertura de testes
* **Data:** Dezembro de 2026

## Resumo
Durante a extração das rotinas de pré-processamento do notebook para `src/preprocessamento.py` e a escrita dos testes unitários com casos de borda, foram registrados os seguintes defeitos/ajustes identificados e corrigidos antes da entrega final:

| ID | Título | Módulo / Função | Severidade | Passos para Reproduzir | Resultado Esperado | Resultado Obtido | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **DEF-01** | Falta de tratamento para imagens duplicadas com rótulos conflitantes no notebook original | `src/preprocessamento.py` (`remover_duplicatas`) | Alta | Passar um lote contendo duas imagens idênticas associadas a rótulos distintos (ex.: `"sad"` e `"angry"`) | Descartar ambas as ocorrências conflitantes para evitar ruído no treino | Na versão inicial do notebook, apenas a primeira ocorrência era mantida sem checar conflito de rótulo | Corrigido |
| **DEF-02** | Ausência de validação de faixa de pixels (`0` a `255`) e array vazio na normalização | `src/preprocessamento.py` (`normalizar`) | Média | Chamar `normalizar` com array vazio ou com valores fora do intervalo `[0, 255]` (ex.: `-1` ou `256`) | Lançar `ValueError` explicando o erro de entrada | Divisão direta por `255.0` gerava valores fora de `[0.0, 1.0]` ou array vazio silencioso | Corrigido |
| **DEF-03** | Entrada com número inválido de canais não era rejeitada na conversão para escala de cinza | `src/preprocessamento.py` (`para_cinza`) | Média | Passar um array 3D com `2` canais (ex.: shape `(4, 4, 2)`) para `para_cinza` | Lançar `ValueError` indicando formato de imagem inválido | Comportamento indefinido / erro genérico de indexação | Corrigido |