import pandas as pd

def main():
    """
    Ponto de entrada do programa.

    Lê um arquivo JSON de clientes premium, exibe as colunas e tipos de dados,
    e filtra os clientes com saldo superior a 2000.
    """
    # arquivo de configuração
    nome_arquivo = "clientes_premium.json"

    # variavel de trabalho
    limite_saldo = 2000

    # ler o arquivo JSON e obter um DataFrame
    df_clientes = ler_json(nome_arquivo)

    if df_clientes is None:
        print("Não foi possível ler os dados dos clientes.")
        return
    
    #filtrar clientes
    clientes_filtrados = filtrar_clientes(df_clientes, limite_saldo)

    if clientes_filtrados.empty:
        print(f"Nenhum cliente possui saldo superior a {limite_saldo}.")
        return
    
    # imprimir resultados
    gerar_relatorio(df_clientes, clientes_filtrados)

def ler_json(nome_arquivo):
    """
    Lê um arquivo JSON e retorna um DataFrame.

    Args:
        nome_arquivo (str): Nome do arquivo JSON a ser lido.

    Returns:
        pandas.DataFrame: DataFrame contendo os dados do JSON.
    """
    try:
        df = pd.read_json(nome_arquivo, orient='index')
        return df
    except FileNotFoundError:
        print(f"Arquivo '{nome_arquivo}' não encontrado.")
    except ValueError:
        print(f"Erro ao ler o arquivo '{nome_arquivo}'.")

def filtrar_clientes(df_clientes, limite_saldo):
    """
    Filtra clientes com saldo superior a um limite especificado.

    Args:
        df_clientes (pandas.DataFrame): DataFrame contendo os dados dos clientes.
        limite_saldo (float): Limite de saldo para filtrar os clientes.

    Returns:
        pandas.DataFrame: DataFrame contendo apenas os clientes que atendem ao critério.
    """
    resultado = df_clientes[df_clientes['saldo'] > limite_saldo]
    return resultado

def gerar_relatorio(df_clientes, clientes_filtrados):
    """
    Exibe o relatório com colunas, tipos de dados e clientes filtrados.

    Args:
        df_clientes (pandas.DataFrame): DataFrame contendo todos os clientes.
        clientes_filtrados (pandas.DataFrame): DataFrame contendo apenas clientes com saldo > 2000.
    """
    print("Colunas disponíveis:")
    print(df_clientes.columns)

    print("\nTipos de dados:")
    print(df_clientes.dtypes)

    print("\nClientes com saldo superior a 2000:")
    print(clientes_filtrados)

# corpo principal
if __name__ == "__main__":
    main()
