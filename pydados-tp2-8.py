import json

def main():
    """
    Executa o fluxo de gravação e leitura de clientes em JSON.

    Cria um dicionário de clientes, grava os dados em um arquivo JSON e lê o
    conteúdo desse arquivo para exibir no console.
    """
    clientes = {
    "Ana Costa": {"cidade": "RJ", "saldo": 1250.75},
    "Bruno Lima": {"cidade": "SP", "saldo": 980.40}
}
    # variaveis de configuração
    nome_arquivo = "clientes_sj90.json"

    # gravar dados dos clientes em arquivo JSON
    gravar_json(nome_arquivo, clientes)

    # ler e exibir o conteúdo do arquivo JSON
    ler_json(nome_arquivo)

def gravar_json(nome_arquivo, clientes):
    """
    Grava os dados dos clientes em um arquivo JSON.

    Args:
        nome_arquivo (str): Nome do arquivo a ser criado.
        clientes (dict): Dicionário contendo os dados dos clientes.
    """
    with open(nome_arquivo, 'w', encoding='utf-8') as arquivo:
        json.dump(clientes, arquivo, ensure_ascii=False, indent=4)
        print(f"Dados dos clientes gravados com sucesso em '{nome_arquivo}'.")


def ler_json(nome_arquivo):
    """
    Lê os dados dos clientes de um arquivo JSON.

    Args:
        nome_arquivo (str): Nome do arquivo a ser lido.
    """
    try:
        with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
            clientes = json.load(arquivo)
            print(f"Conteúdo do arquivo '{nome_arquivo}':")

            for nome, dados in clientes.items():
                    print(
                        f"Cliente: {nome} | "
                        f"Cidade: {dados['cidade']} | "
                        f"Saldo: R${dados['saldo']:.2f}"
    )
    except FileNotFoundError:
        print(f"Arquivo '{nome_arquivo}' não encontrado.")
    except json.JSONDecodeError:
        print(f"Erro ao decodificar o arquivo '{nome_arquivo}'.")

# corpo principal
if __name__ == "__main__":
    main()