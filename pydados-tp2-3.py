import time

def main():
    """
    Função principal que configura e executa a comparação de performance.
    
    Inicializa dados de sensores em duas estruturas diferentes (lista e dicionário),
    define parâmetros de teste e chama a função de processamento principal para
    realizar a análise comparativa de performance.
    """
    # variaveis de trabalho
    sensores_lista = [("S1", 34), ("S2", 36), ("S3", 37), ("S4", 38)]
    sensores_dict = {"S1": 34, "S2": 36, "S3": 37, "S4": 38}

    # variaveis de controle
    argumento_pesquisa = "S3"
    qtde_execucoes = 10000

    processamento_principal(qtde_execucoes, 
                            argumento_pesquisa, 
                            sensores_lista, 
                            sensores_dict)

def processamento_principal(qtde_execucoes, 
                            argumento_pesquisa, 
                            sensores_lista, 
                            sensores_dict):
    """
    Executa múltiplas iterações de busca em lista e dicionário medindo tempos.
    
    Realiza buscas repetidas em ambas as estruturas de dados, capturando o tempo
    de execução de cada operação para análise comparativa de performance.
    
    Args:
        qtde_execucoes (int): Número de vezes que a busca será executada em cada estrutura.
        argumento_pesquisa (str): Identificador do sensor a ser procurado.
        sensores_lista (list): Lista de tuplas contendo pares (sensor_id, temperatura).
        sensores_dict (dict): Dicionário com sensor_id como chave e temperatura como valor.
    """
    tempos_lista = []
    tempos_dict = []

    for _ in range(qtde_execucoes):    
        # medição do tempo para busca na lista
        inicio = time.perf_counter()
        processar_lista(argumento_pesquisa, sensores_lista)
        fim = time.perf_counter()
        tempos_lista.append(fim - inicio)

        # medição do tempo para busca no dicionário
        inicio = time.perf_counter()
        processar_dicionario(argumento_pesquisa, sensores_dict)
        fim = time.perf_counter()
        tempos_dict.append(fim - inicio)

    gerar_relatorio(tempos_lista, tempos_dict, qtde_execucoes)

def processar_lista(chave, sensores_lista):
    """
    Busca sequencial de uma chave em uma lista de tuplas.
    
    Realiza uma busca linear iterando sobre os elementos da lista até encontrar
    o sensor com a chave especificada.
    
    Args:
        chave (str): Identificador do sensor a ser procurado.
        sensores_lista (list): Lista de tuplas (sensor_id, valor).
    
    Returns:
        int: Valor associado ao sensor encontrado 
    
    Examples:
        >>> sensores = [("S1", 34), ("S2", 36), ("S3", 37)]
        >>> processar_lista("S2", sensores)
        36
    """
    for sensor, valor in sensores_lista: 
        if sensor == chave:
            return valor

def processar_dicionario(chave, sensores_dict):
    """
    Busca de acesso direto em um dicionário.
    
    Acessa diretamente a chave no dicionário, aproveitando a operação O(1)
    de lookup em dicionários Python.
    
    Args:
        chave (str): Identificador do sensor a ser procurado.
        sensores_dict (dict): Dicionário com sensor_id como chave.
    
    Returns:
        int: Valor associado à chave (temperatura do sensor).
    
    Examples:
        >>> sensores = {"S1": 34, "S2": 36, "S3": 37}
        >>> processar_dicionario("S2", sensores)
        36
    """
    return sensores_dict[chave]

def gerar_relatorio(tempos_lista, tempos_dict, qtde_execucoes):
    """
    Gera relatório comparativo de performance entre lista e dicionário.
    
    Calcula as médias de tempo de execução para cada estrutura de dados
    e exibe um relatório comparativo com alta precisão.
    
    Args:
        tempos_lista (list): Lista com tempos de execução das buscas em lista.
        tempos_dict (list): Lista com tempos de execução das buscas em dicionário.
        qtde_execucoes (int): Número total de execuções realizadas.
    """
    tempo_medio_lista = calcular_tempo_medio(tempos_lista)
    tempo_medio_dict = calcular_tempo_medio(tempos_dict)

    print("# Relatório de Comparação de Desempenho\n")
    print(f"Execuções: {qtde_execucoes}")
    print(f"Tempo médio (lista): {tempo_medio_lista:.8f} segundos")
    print(f"Tempo médio (dicionário): {tempo_medio_dict:.8f} segundos")

def calcular_tempo_medio(tempos):
    """
    Calcula o tempo médio a partir de uma lista de tempos.
    
    Args:
        tempos (list): Lista de tempos de execução.
    
    Returns:
        float: Tempo médio calculado.
    """
    return sum(tempos) / len(tempos)
    
# corpo principal
if __name__ == "__main__":
    main()