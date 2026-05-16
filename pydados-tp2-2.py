def main():
    contas = [
        ("001-RJ", "Ana Costa", 1250.75),
        ("001-RJ", "Bruno Lima", 980.40),
        ("002-SP", "Carla Nunes", 870.30),
        ("002-SP", "Daniel Souza", 1150.10)
]
    # agrupar clientes por agência
    agencias_agrupadas = agrupar_agencias(contas)

    # imprimir relatório formatado
    gerar_relatorio_agencias(agencias_agrupadas)

def agrupar_agencias(contas):
    """
    Agrupa clientes por agência.

    Args:
        contas (list of tuples): Lista de tuplas contendo (agência, nome, saldo).

    Returns:
        dict: Dicionário onde as chaves são as agências e os valores são dicionários
              com nome do cliente como chave e saldo como valor.
    """
    agrupamento_agencias = {}

    for agencia, nome, saldo in contas:
        if agencia not in agrupamento_agencias:
            agrupamento_agencias[agencia] = {}
        agrupamento_agencias[agencia][nome] = saldo

    return agrupamento_agencias

def gerar_relatorio_agencias(agencias_agrupadas):
    """
    Gera um relatório formatado das agências e seus clientes.

    Args:
        agencias_agrupadas (dict): Dicionário de agências agrupadas.

    """
    relatorio = "Relatório de Agências e Clientes\n"
    relatorio += "===============================\n"

    for agencia, clientes in agencias_agrupadas.items():
        relatorio += f"Agência: {agencia}\n"
        for nome, saldo in clientes.items():
            relatorio += f"  Cliente: {nome} | Saldo: R${saldo:.2f}\n"
        relatorio += f"  Total de Clientes: {len(clientes)}"
        relatorio += "\n"
        
    print(relatorio)
    
# corpo principal
if __name__ == "__main__":
    main()