import json
from datetime import datetime

def menu_principal():
    """
    Loop principal do sistema SJ90.
    """
    historico = []
    clientes = {}
    contas_inativas = {
        "C101": 5,
        "C102": 13,
        "C103": 8,
        "C104": 15,
        "C105": 3,
        "C106": 24,
        "C107": 11
    }

    while True:
        print("\n======== MENU SJ90 ========")
        print("1. Cadastrar ou atualizar cliente")
        print("2. Remover contas inativas")
        print("3. Exibir clientes premium")
        print("4. Gerar relatório consolidado")
        print("5. Sair e gerar histórico de ações")
        print("============================")

        try:
            opcao = int(input("\nEscolha uma opção: "))
            if opcao == 1:
                id_cliente = input("Digite o ID do cliente: ")
                nome = input("Digite o nome: ")
                cidade = input("Digite a cidade: ")
                saldo = float(input("Digite o saldo inicial: "))

                atualizar_clientes(
                    clientes,
                    id_cliente,
                    nome,
                    cidade,
                    saldo
                )

                print("\nCliente adicionado com sucesso.")
                print(clientes[id_cliente])

                registrar_historico(
                    historico,
                    f"Cadastrado cliente {nome} (ID {id_cliente})"
                )
            elif opcao == 2:
                limite = int(
                    input("Digite o limite de meses inativos: ")
                )

                removidas, contas_restantes = remover_inativas(
                    contas_inativas,
                    limite
                )

                print(f"\nContas removidas: {removidas}")
                print(f"Contas restantes: {contas_restantes}")

                registrar_historico(
                    historico,
                    f"Removidas contas inativas acima de {limite} meses"
                )
            elif opcao == 3:
                exibir_clientes_premium("clientes_premium.json")

                registrar_historico(
                    historico,
                    "Exibidos clientes premium"
                )
            elif opcao == 4:
                gerar_relatorio_consolidado()

                registrar_historico(
                    historico,
                    "Relatório consolidado gerado"
                )
            elif opcao == 5:
                print("\nEncerrando o sistema...")

                registrar_historico(
                    historico,
                    "Programa encerrado e log gravado com sucesso"
                )

                salvar_historico(
                    "log_sj90.txt",
                    historico
                )

                exibir_historico("log_sj90.txt")

                print("\nArquivo gerado: log_sj90.txt")
                break
            else:
                print("❌ Opção inválida.")
        except ValueError:
            print("❌ Erro: digite apenas valores válidos.")

def atualizar_clientes(clientes, id_cliente, nome, cidade, saldo):
    """
    Cadastra ou atualiza um cliente no sistema.

    Args:
        clientes (dict): Dicionário contendo os clientes cadastrados.
        id_cliente (str): ID do cliente.
        nome (str): Nome do cliente.
        cidade (str): Cidade do cliente.
        saldo (float): Saldo inicial do cliente.
    """
    clientes[id_cliente] = {
        "nome": nome,
        "cidade": cidade,
        "saldo": saldo
    }

def remover_inativas(contas, limite):
    """
    Remove contas inativas acima do limite informado.

    Args:
        contas (dict): Dicionário contendo contas e meses inativos.
        limite (int): Limite máximo permitido.

    Returns:
        tuple:
            removidas (list): Lista de contas removidas.
            contas (dict): Dicionário atualizado.
    """
    removidas = []

    for conta in list(contas.keys()):
        if contas[conta] > limite:
            removidas.append(conta)
            del contas[conta]

    return removidas, contas

def exibir_clientes_premium(nome_arquivo):
    """
    Exibe clientes premium a partir de um arquivo JSON.

    Args:
        nome_arquivo (str): Nome do arquivo JSON.
    """
    try:
        with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
            clientes = json.load(arquivo)

            print("\n=== CLIENTES PREMIUM ===")

            for nome in clientes.keys():
                print(nome)

    except FileNotFoundError:
        print(f"Arquivo '{nome_arquivo}' não encontrado.")

    except json.JSONDecodeError:
        print(f"Erro ao ler o arquivo '{nome_arquivo}'.")

def gerar_relatorio_consolidado():
    """
    Simula a geração do relatório consolidado.
    """
    print("\nRelatório consolidado gerado com sucesso.")
    print("Arquivo: relatorio_sj90.csv")

def registrar_historico(historico, mensagem):
    """
    Registra uma ação no histórico.

    Args:
        historico (list): Lista contendo histórico das ações.
        mensagem (str): Mensagem da ação executada.
    """
    data_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    registro = f"[{data_hora}] Ação executada: {mensagem}"
    historico.append(registro)

def salvar_historico(nome_arquivo, historico):
    """
    Salva o histórico em arquivo texto.

    Args:
        nome_arquivo (str): Nome do arquivo de log.
        historico (list): Lista de ações executadas.
    """
    with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
        for registro in historico:
            arquivo.write(registro + "\n")

def exibir_historico(nome_arquivo):
    """
    Exibe o conteúdo do arquivo de log.

    Args:
        nome_arquivo (str): Nome do arquivo de log.
    """
    try:
        with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
            print("\n=== HISTÓRICO DE AÇÕES ===")

            for linha in arquivo:
                print(linha.strip())

    except FileNotFoundError:
        print(f"Arquivo '{nome_arquivo}' não encontrado.")

# corpo principal
if __name__ == "__main__":
    menu_principal()