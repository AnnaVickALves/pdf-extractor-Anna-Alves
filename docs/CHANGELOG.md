# Changelog

Este arquivo registra todas as alterações notáveis feitas no projeto **PDF Extractor**.

## [1.0.0] - 2026-02-19

### Adicionado
- **Interface Interativa (Menu):** Criado um sistema de menu para facilitar a escolha de arquivos sem digitar comandos complexos.
- **Extração de Texto:** Implementada a funcionalidade principal utilizando a biblioteca `pypdf`.
- **Filtro de Páginas:** Adicionado suporte para extrair páginas específicas ou intervalos (ex: 1-3, 5).
- **Exportação de Arquivos:** Opção de salvar o resultado em `.txt` com codificação UTF-8.
- **Estrutura de Pastas:** Criada a pasta `input_pdfs/` para organização de documentos de entrada.

### Corrigido
- **Tratamento de Espaços:** Ajustada a leitura de nomes de arquivos com espaços e caracteres especiais.
- **Validação de Arquivos:** Adicionada verificação para evitar erros quando o arquivo PDF não existe.

### Segurança
- Adicionado arquivo `.gitignore` para evitar o envio de arquivos de cache (`__pycache__`) e PDFs de teste para o repositório.
