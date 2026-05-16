def main():
    """
    Executa a análise de campanhas de clientes.

    Define os conjuntos de clientes para cada campanha, calcula interseções e exclusivos,
    e imprime os resultados no console.
    """
    campanha_credito_rapido = {
    1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1010, 1012
}
    campanha_invest_plus = {
    1005, 1006, 1009, 1010, 1011, 1012, 1013, 1014
}

    campanha_cashback_fidelidade = {
    1001, 1003, 1005, 1011, 1015, 1016, 1017, 1018
}

    # clientes que participam de todas as campanhas
    clientes_todas_campanhas = sorted(obter_clientes_todas_campanhas(campanha_credito_rapido, 
                                                              campanha_invest_plus, 
                                                              campanha_cashback_fidelidade))    
    
    print("\nClientes que participam de todas as campanhas:", clientes_todas_campanhas)

    # clientes que participam de pelo menos duas campanhas
    clientes_duas_campanhas = sorted(obter_clientes_duas_campanhas(campanha_credito_rapido, 
                                                                  campanha_invest_plus, 
                                                                  campanha_cashback_fidelidade))

    # clientes exclusivos de cada campanha
    exclusivos_credito_rapido = obter_exclusivos_credito_rapido(campanha_credito_rapido, 
                                                               campanha_invest_plus, 
                                                               campanha_cashback_fidelidade)
    exclusivos_invest_plus = obter_exclusivos_invest_plus(campanha_credito_rapido, 
                                                          campanha_invest_plus, 
                                                          campanha_cashback_fidelidade)
    exclusivos_cashback_fidelidade = obter_exclusivos_cashback_fidelidade(campanha_credito_rapido, 
                                                                           campanha_invest_plus, 
                                                                           campanha_cashback_fidelidade)

    # total combinado de clientes únicos
    clientes_unicos = obter_clientes_unicos(campanha_credito_rapido, 
                                         campanha_invest_plus, 
                                         campanha_cashback_fidelidade)
                                
    print("Clientes que participam de pelo menos duas campanhas:", clientes_duas_campanhas)
    print("\nClientes exclusivos:")
    print("     Crédito Rápido:", sorted(exclusivos_credito_rapido))
    print("     Invest Plus:", sorted(exclusivos_invest_plus))
    print("     Cashback Fidelidade:", sorted(exclusivos_cashback_fidelidade))
    print("Total combinado de clientes únicos:", len(clientes_unicos))

def obter_clientes_todas_campanhas(campanha_credito_rapido, 
                                   campanha_invest_plus, 
                                   campanha_cashback_fidelidade):
    """
    Obtém clientes que participam de todas as três campanhas.

    Args:
        campanha_credito_rapido (set): Conjunto de IDs de clientes na campanha Crédito Rápido.
        campanha_invest_plus (set): Conjunto de IDs de clientes na campanha Invest Plus.
        campanha_cashback_fidelidade (set): Conjunto de IDs de clientes na campanha Cashback Fidelidade.

    Returns:
        set: Conjunto de IDs de clientes presentes em todas as campanhas.
    """
    return (campanha_credito_rapido & 
            campanha_invest_plus & 
            campanha_cashback_fidelidade)

def obter_clientes_duas_campanhas(campanha_credito_rapido, 
                                  campanha_invest_plus, 
                                  campanha_cashback_fidelidade):
    """
    Obtém clientes que participam de pelo menos duas campanhas.

    Args:
        campanha_credito_rapido (set): Conjunto de IDs de clientes na campanha Crédito Rápido.
        campanha_invest_plus (set): Conjunto de IDs de clientes na campanha Invest Plus.
        campanha_cashback_fidelidade (set): Conjunto de IDs de clientes na campanha Cashback Fidelidade.

    Returns:
        set: Conjunto de IDs de clientes presentes em pelo menos duas campanhas.
    """
    return (
        (campanha_credito_rapido & campanha_invest_plus) | 
        (campanha_credito_rapido & campanha_cashback_fidelidade) | 
        (campanha_invest_plus & campanha_cashback_fidelidade)
    )
def obter_exclusivos_credito_rapido(campanha_credito_rapido, 
                                   campanha_invest_plus, 
                                   campanha_cashback_fidelidade):
    """
    Obtém clientes exclusivos da campanha Crédito Rápido.

    Args:
        campanha_credito_rapido (set): Conjunto de IDs de clientes na campanha Crédito Rápido.
        campanha_invest_plus (set): Conjunto de IDs de clientes na campanha Invest Plus.
        campanha_cashback_fidelidade (set): Conjunto de IDs de clientes na campanha Cashback Fidelidade.

    Returns:
        set: Conjunto de IDs de clientes presentes apenas na campanha Crédito Rápido.
    """
    return (campanha_credito_rapido - 
            campanha_invest_plus - 
            campanha_cashback_fidelidade)

def obter_exclusivos_invest_plus(campanha_credito_rapido, 
                                 campanha_invest_plus, 
                                 campanha_cashback_fidelidade):
    """
    Obtém clientes exclusivos da campanha Invest Plus.

    Args:
        campanha_credito_rapido (set): Conjunto de IDs de clientes na campanha Crédito Rápido.
        campanha_invest_plus (set): Conjunto de IDs de clientes na campanha Invest Plus.
        campanha_cashback_fidelidade (set): Conjunto de IDs de clientes na campanha Cashback Fidelidade.

    Returns:
        set: Conjunto de IDs de clientes presentes apenas na campanha Invest Plus.
    """
    return (campanha_invest_plus - 
            campanha_credito_rapido - 
            campanha_cashback_fidelidade)

def obter_exclusivos_cashback_fidelidade(campanha_credito_rapido, 
                                        campanha_invest_plus, 
                                        campanha_cashback_fidelidade):
    """
    Obtém clientes exclusivos da campanha Cashback Fidelidade.

    Args:
        campanha_credito_rapido (set): Conjunto de IDs de clientes na campanha Crédito Rápido.
        campanha_invest_plus (set): Conjunto de IDs de clientes na campanha Invest Plus.
        campanha_cashback_fidelidade (set): Conjunto de IDs de clientes na campanha Cashback Fidelidade.

    Returns:
        set: Conjunto de IDs de clientes presentes apenas na campanha Cashback Fidelidade.
    """
    return (campanha_cashback_fidelidade - 
            campanha_credito_rapido - 
            campanha_invest_plus)


def obter_clientes_unicos(campanha_credito_rapido, 
                          campanha_invest_plus, 
                          campanha_cashback_fidelidade):
    """Obtém o conjunto único de todos os clientes das campanhas.

    Args:
        campanha_credito_rapido (set): Conjunto de IDs de clientes na campanha Crédito Rápido.
        campanha_invest_plus (set): Conjunto de IDs de clientes na campanha Invest Plus.
        campanha_cashback_fidelidade (set): Conjunto de IDs de clientes na campanha Cashback Fidelidade.

    Returns:
        set: Conjunto de IDs de todos os clientes únicos das três campanhas.
    """
    return (campanha_credito_rapido | 
            campanha_invest_plus | 
            campanha_cashback_fidelidade)

# corpo principal
if __name__ == "__main__":
    main()