import json

def main():
    """
    Ponto de entrada do programa.

    Lê clientes de um arquivo JSON, filtra os clientes premium e grava o
    resultado em um segundo arquivo JSON.
    """
    # arquivos de configuração
    nome_arquivo = "clientes_sj90.json"
    nome_arquivo_premium = "clientes_premium.json"

    # filtra clientes premium
    clientes_premium = ler_json(nome_arquivo)

    # grava clientes premium em um novo arquivo JSON
    gravar_json(nome_arquivo_premium, clientes_premium)
    print(f"Número total de clientes premium exportados: {len(clientes_premium)}")

def ler_json(nome_arquivo):
    """
    Lê clientes de um arquivo JSON e filtra os clientes premium.

    Args:
        nome_arquivo (str): Nome do arquivo JSON a ser lido.

    Returns:
        dict: Dicionário contendo apenas clientes com saldo maior que 1000.
        None: Retorna None se ocorrer erro ao abrir ou decodificar o arquivo.
    """
    try:
        with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
            clientes = json.load(arquivo)
            clientes_premium = {}

            for nome, dados in clientes.items():
                    if dados['saldo'] > 1000:
                         clientes_premium[nome] = dados
            return clientes_premium
    
    except FileNotFoundError:
        print(f"Arquivo '{nome_arquivo}' não encontrado.")
    except json.JSONDecodeError:
        print(f"Erro ao decodificar o arquivo '{nome_arquivo}'.")

def gravar_json(nome_arquivo, clientes):
    """
    Grava os dados dos clientes em um arquivo JSON.

    Args:
        nome_arquivo (str): Nome do arquivo a ser criado.
        clientes (dict): Dicionário contendo os dados dos clientes.
    """
    with open(nome_arquivo, 'w', encoding='utf-8') as arquivo:
        json.dump(clientes, arquivo, ensure_ascii=False, indent=4)
        print(f"Dados dos clientes premium gravados com sucesso em '{nome_arquivo}'.")

# corpo principal
if __name__ == "__main__":
    main()
