import argparse
import sys
import os
from extrator import extrair_texto_pdf

def parse_paginas(paginas_str):
    """
    Converte strings como '1-3,5' em uma lista de índices [0, 1, 2, 4].
    """
    indices = []
    try:
        for parte in paginas_str.split(','):
            if '-' in parte:
                inicio, fim = map(int, parte.split('-'))
                # Converte para índice 0 (Página 1 vira índice 0)
                indices.extend(range(inicio - 1, fim))
            else:
                indices.append(int(parte) - 1)
        return sorted(list(set(indices)))
    except ValueError:
        print("Erro: Formato de páginas inválido. Use números ou intervalos (ex: 1-3,5).")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(description="Extrator de Texto de PDF - Projeto Acadêmico")
    
    # Argumentos obrigatórios e opcionais
    parser.add_argument("--input", required=True, help="Caminho do arquivo PDF.")
    parser.add_argument("--pages", help="Páginas específicas (ex: 1-3,5,10).")
    parser.add_argument("--output", help="Caminho do arquivo .txt para salvar (opcional).")

    args = parser.parse_args()

    # Validação de arquivo inexistente (Requisito 3)
    if not os.path.exists(args.input):
        print(f"Erro: O arquivo '{args.input}' não existe.")
        return

    # Processa as páginas se houver o argumento --pages
    lista_paginas = parse_paginas(args.pages) if args.pages else None

    # Executa a extração
    resultado = extrair_texto_pdf(args.input, lista_paginas)

    # Exibir ou Salvar
    if args.output:
        try:
            # Requisito: Saída em UTF-8
            with open(args.output, "w", encoding="utf-8") as f:
                f.write(resultado)
            print(f"✅ Sucesso! Texto salvo em: {args.output}")
        except Exception as e:
            print(f"Erro ao salvar arquivo: {e}")
    else:
        print("\n=== CONTEÚDO EXTRAÍDO ===")
        print(resultado)
        print("==========================\n")

if __name__ == "__main__":
    main()
