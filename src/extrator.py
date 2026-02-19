from pypdf import PdfReader

def extrair_texto_pdf(caminho_pdf, paginas_selecionadas=None):
    """
    Lê um PDF e extrai o texto de páginas específicas ou de todas.
    
    Args:
        caminho_pdf (str): Caminho para o arquivo .pdf
        paginas_selecionadas (list): Lista de inteiros (índices 0-based) das páginas.
        
    Returns:
        str: Texto extraído ou mensagem de erro.
    """
    try:
        reader = PdfReader(caminho_pdf)
        texto_completo = []

        # Tratar PDF criptografado
        if reader.is_encrypted:
            return "Erro: O PDF está criptografado/protegido por senha."

        # Define quais páginas ler (todas ou seleção específica)
        indices = paginas_selecionadas if paginas_selecionadas is not None else range(len(reader.pages))

        for i in indices:
            # Página fora do intervalo
            if i < 0 or i >= len(reader.pages):
                print(f"Aviso: A página {i+1} não existe no arquivo e foi ignorada.")
                continue
                
            pagina = reader.pages[i]
            texto_extraido = pagina.extract_text()
            
            # PDF sem texto extraível (ex: imagens/escaneado)
            if not texto_extraido or texto_extraido.strip() == "":
                texto_completo.append(f"--- Página {i+1}: [Conteúdo não extraível ou imagem] ---")
            else:
                texto_completo.append(texto_extraido)

        return "\n".join(texto_completo)

    except FileNotFoundError:
        return "Erro: O arquivo PDF não foi encontrado no caminho especificado."
    except Exception as e:
        return f"Erro inesperado: {str(e)}"