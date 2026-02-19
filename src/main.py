import argparse
import sys
import os
# Importa a função de extração do arquivo extrator.py
from extrator import extrair_texto_pdf

def parse_paginas(paginas_str):
    """
    Converte strings como '1-3,5' em uma lista de índices zero-based [0, 1, 2, 4].
    Trata o erro caso o formato digitado seja inválido.
    """
    indices = []
    try:
        if not paginas_str:
            return None
        # Divide a string pelas vírgulas
        for parte in paginas_str.split(','):
            if '-' in parte:
                # Trata intervalos como 1-3
                inicio, fim = map(int, parte.split('-'))
                indices.extend(range(inicio - 1, fim))
            else:
                # Trata números únicos
                indices.append(int(parte) - 1)
        # Remove duplicatas e ordena as páginas
        return sorted(list(set(indices)))
    except ValueError:
        print("Erro: Formato de páginas inválido. Use números ou intervalos (ex: 1-3,5).")
        return None

def processar_extracao(arquivo_input, paginas_str, arquivo_output):
    """
    Faz a ponte entre a entrada do usuário e a função de extração.
    Decide se o resultado será impresso na tela ou salvo em arquivo UTF-8.
    """
    # Validação de segurança: o arquivo existe?
    if not os.path.exists(arquivo_input):
        print(f"Erro: O arquivo '{arquivo_input}' não foi encontrado.")
        return

    # Converte a string de páginas em lista de índices
    lista_paginas = parse_paginas(paginas_str)
    
    # Chama a função principal do motor de extração
    resultado = extrair_texto_pdf(arquivo_input, lista_paginas)

    # Verifica se deve salvar em arquivo ou exibir no terminal
    if arquivo_output:
        try:
            # Requisito Funcional: Salvar em arquivo .txt com encoding UTF-8
            with open(arquivo_output, "w", encoding="utf-8") as f:
                f.write(resultado)
            print(f"Sucesso! Texto extraído e salvo em: {arquivo_output}")
        except Exception as e:
            print(f"Erro ao salvar arquivo: {e}")
    else:
        # Exibição simples no terminal
        print("\n=== CONTEÚDO EXTRAÍDO ===")
        print(resultado)
        print("==========================\n")

def mostrar_menu():
    """
    Interface amigável que guia o usuário sem necessidade de digitar comandos complexos.
    """
    print("\n" + "="*50)
    print("PDF EXTRACTOR - MENU INTERATIVO ")
    print("="*50)
    
    # Define e cria a pasta de entrada caso não exista
    pasta_input = "input_pdfs"
    if not os.path.exists(pasta_input):
        os.makedirs(pasta_input)
        print(f"[*] Pasta '{pasta_input}' criada. Coloque seus arquivos PDF nela!")
        return

    # Lista apenas arquivos .pdf na pasta
    arquivos = [f for f in os.listdir(pasta_input) if f.endswith('.pdf')]
    
    if not arquivos:
        print(f"Nenhum PDF encontrado na pasta '{pasta_input}'.")
        return

    print("Arquivos disponíveis para extração:")
    for i, arquivo in enumerate(arquivos, 1):
        print(f"{i}. {arquivo}")
    
    try:
        # Seleção do arquivo
        escolha = int(input("\nEscolha o número do arquivo: ")) - 1
        if escolha < 0 or escolha >= len(arquivos):
            print("Opção fora do intervalo.")
            return
            
        pdf_caminho = os.path.join(pasta_input, arquivos[escolha])
        
        # Opções de extração
        paginas = input("Deseja páginas específicas? (Ex: 1-3,5 ou Enter para todas): ")
        
        # Pergunta personalizada: Salvar ou não?
        deseja_salvar = input("Você deseja salvar o resultado em um arquivo .txt? (s/n): ").lower()
        
        caminho_saida = None
        if deseja_salvar == 's':
            caminho_saida = input("Digite o nome do arquivo de saída (Ex: resultado.txt): ")
            # Garante que o arquivo tenha a extensão .txt
            if not caminho_saida.endswith(".txt"):
                caminho_saida += ".txt"
        
        # Executa a operação escolhida no menu
        processar_extracao(pdf_caminho, paginas, caminho_saida)
        
    except ValueError:
        print("Erro: Digite apenas números para escolher o arquivo.")

def main():
    """
    Ponto de entrada do programa. 
    Diferencia se o usuário quer usar o Menu ou a Linha de Comando (CLI).
    """
    # Se o usuário não passou argumentos (ex: py src/main.py), abre o Menu
    if len(sys.argv) == 1:
        mostrar_menu()
    else:
        # Se passou argumentos (ex: --input), usa o modo CLI (Requisito do Projeto)
        parser = argparse.ArgumentParser(description="Extrator de Texto de PDF - Projeto Acadêmico")
        parser.add_argument("--input", required=True, help="Caminho do arquivo PDF.")
        parser.add_argument("--pages", help="Páginas específicas (ex: 1-3,5).")
        parser.add_argument("--output", help="Arquivo .txt para salvar.")

        args = parser.parse_args()
        processar_extracao(args.input, args.pages, args.output)

if __name__ == "__main__":
    main()