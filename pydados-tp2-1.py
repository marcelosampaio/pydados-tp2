def main():
    """Executa a sequência principal de processamento de clientes.

    Cria um conjunto inicial de clientes, aplica atualizações de teste e exibe o
    resultado final.
    """

    clientes = {
        501: {"nome": "Ana Costa", "cidade": "Rio de Janeiro", "saldo": 1250.75},
        502: {"nome": "Bruno Lima", "cidade": "São Paulo", "saldo": 980.40},
        503: {"nome": "Carla Nunes", "cidade": "Belo Horizonte", "saldo": 870.30},
        504: {"nome": "Diego Santos", "cidade": "Curitiba", "saldo": -10.00},
        505: {"nome": "Elaine Martins", "cidade": "Recife", "saldo": 1530.25}
    }

    # processamento dos testes
    atualizar_clientes(clientes, 506, "Fábio Mendes", "Fortaleza", 720.00)
    atualizar_clientes(clientes, 502, "Bruno Lima", "São Paulo", 1180.90)
    atualizar_clientes(clientes, 504, "Diego Santos", "Curitiba", -50.00)

    # impressão dos resultados
    exibir_resultados(clientes)

def atualizar_clientes(clientes, id_cliente, nome, cidade, saldo):
    """Atualiza ou remove um cliente no cadastro.

    Se o saldo informado for negativo e o cliente existir, remove o cliente do
    dicionário. Caso contrário, adiciona ou atualiza os dados do cliente.

    Args:
        clientes (dict): Dicionário principal de clientes.
        id_cliente (int): ID do cliente.
        nome (str): Nome do cliente.
        cidade (str): Cidade do cliente.
        saldo (float): Saldo do cliente.

    Returns:
        dict: Dicionário de clientes atualizado.
    """
    if saldo < 0:
        if id_cliente in clientes:
            del clientes[id_cliente]
            print(f"Cliente {id_cliente} removido por saldo negativo.")
        else:
            print(f"Cliente {id_cliente} não foi adicionado por saldo negativo.")
    else:
        clientes[id_cliente] = {
            "nome": nome,
            "cidade": cidade,
            "saldo": saldo
        }

        if id_cliente in clientes:
            print(f"Cliente {id_cliente} adicionado/atualizado com sucesso.")

    return clientes

def exibir_resultados(clientes):
    """Exibe o cadastro de clientes formatado no console.

    Args:
        clientes (dict): Dicionário de clientes a ser exibido.
    """

    print("\n*** CLIENTES ATUALIZADOS ***")
    for id_cliente, info in clientes.items():
        print(
            f"id: {id_cliente} | "
            f"nome: {info['nome']} | "
            f"cidade: {info['cidade']} | "
            f"saldo: {info['saldo']:.2f}"
        )

# corpo principal
if __name__ == "__main__":
    main()