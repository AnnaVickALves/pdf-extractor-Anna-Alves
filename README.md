# Extrator de Texto PDF 🛠️

Este projeto extrai texto de arquivos PDF de forma modular e eficiente.

## 🚀 Como usar

1. Instale as dependências:
   ```bash
    py -m pip install -r requirements.txt

2. Extrair todas as páginas:
    py src/main.py --input "Castello - Integração (1).pdf"

3. Extrair páginas específicas:
    py src/main.py --input "input_pdfs/Castello - Integração (1).pdf" --pages 1-3,5

4. Salvar o resultado em um arquivo .txt:
    py src/main.py --input "input_pdfs/Castello - Integração (1).pdf" --output resultado.txt