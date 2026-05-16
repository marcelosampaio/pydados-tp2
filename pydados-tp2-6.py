def main():
    contas_inativas = {
    "C101": 5,
    "C102": 13,
    "C103": 8,
    "C104": 15,
    "C105": 3,
    "C106": 24,
    "C107": 11
}
    # variaveis de configuração
    limite_inatividade = 12
    
    # remoção de contas inativas
    contas_removidas, contas_ativas = remover_inativas(contas_inativas, limite_inatividade)

    # gerar relatório final
    gerar_relatorio(
        contas_removidas,
        contas_ativas
    )

def remover_inativas(contas_inativas, limite_inatividade):
    """
    Remove contas inativas do dicionário com base no limite de inatividade.

    Args:
        contas_inativas (dict): Dicionário onde as chaves são IDs de clientes e os valores são meses de inatividade.
        limite_inatividade (int): Número mínimo de meses para considerar um cliente como inativo.

    Returns:
        tuple: Uma tupla contendo (contas_removidas, contas_ativas) onde:
            - contas_removidas (list): Lista de IDs de contas removidas.
            - contas_ativas (dict): Dicionário com clientes ativos restantes.
    """
    contas_ativas = {}
    contas_removidas = []
    
    for id_cliente in list(contas_inativas.keys()):
        meses_inativos = contas_inativas[id_cliente]
        
        if meses_inativos > limite_inatividade:
            contas_removidas.append(id_cliente)
            # remoção direta
            del contas_inativas[id_cliente]
        else:
            contas_ativas[id_cliente] = meses_inativos

    return contas_removidas, contas_ativas

def gerar_relatorio(contas_removidas, contas_ativas):
    """
    Gera um relatório formatado das contas removidas e ativas.

    Args:
        contas_removidas (list): Lista de IDs de contas removidas.
        contas_ativas (dict): Dicionário de contas ativas com ID e meses de inatividade.
    """
    ids_removidos = sorted(contas_removidas)
    
    print(f"Contas removidas: {ids_removidos}")
    print(f"Contas restantes: {contas_ativas}")

# corpo principal
if __name__ == "__main__":
    main()
