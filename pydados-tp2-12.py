import pandas as pd

def main():
    """
    Ponto de entrada do programa.

    Lê os arquivos clientes_premium.json e transacoes.csv,
    consolida as informações financeiras e gera um relatório final.
    """

    # arquivos de configuração
    arquivo_clientes = "clientes_premium.json"
    arquivo_transacoes = "transacoes.csv"

    # leitura dos arquivos
    clientes_df = ler_clientes(arquivo_clientes)
    transacoes_df = ler_transacoes(arquivo_transacoes)

    # cálculo de totais financeiros
    total_creditos = calcular_total_creditos(transacoes_df)
    total_debitos = calcular_total_debitos(transacoes_df)

    # consolidação dos dados
    df_consolidado = merge_left(
        clientes_df,
        total_creditos,
        'cliente'
    )

    df_consolidado = merge_left(
        df_consolidado,
        total_debitos,
        'cliente'
    )

    # preencher valores ausentes
    df_consolidado = preencher_nulos(df_consolidado)

    # cálculo do saldo final
    df_consolidado = calcular_saldo_final(df_consolidado)

    # selecionar colunas finais
    relatorio_final = gerar_relatorio_final(df_consolidado)

    # ordenar por saldo final
    relatorio_final = ordenar_por_saldo(relatorio_final)

    # exportar CSV
    gerar_arquivo_csv(relatorio_final, "relatorio_sj90.csv")

    # exibir relatório
    print(relatorio_final)

def ler_clientes(nome_arquivo):
    """
    Lê o arquivo JSON de clientes premium e retorna um DataFrame.

    Args:
        nome_arquivo (str): Nome do arquivo JSON.

    Returns:
        pandas.DataFrame: DataFrame contendo os clientes.
    """
    data_frame = pd.read_json(nome_arquivo, orient='index')

    return (
        data_frame
        .reset_index()
        .rename(columns={
            'index': 'cliente',
            'saldo': 'saldo_inicial'
        })
    )

def ler_transacoes(nome_arquivo):
    """
    Lê o arquivo CSV de transações.

    Args:
        nome_arquivo (str): Nome do arquivo CSV.

    Returns:
        pandas.DataFrame: DataFrame contendo as transações.
    """
    return pd.read_csv(nome_arquivo)

def calcular_total_creditos(transacoes_df):
    """
    Calcula o total de créditos por cliente.

    Args:
        transacoes_df (pandas.DataFrame): DataFrame de transações.

    Returns:
        pandas.DataFrame: Totais de crédito por cliente.
    """
    return (
        transacoes_df[transacoes_df['tipo'] == 'credito']
        .groupby('cliente')['valor']
        .sum()
        .reset_index()
        .rename(columns={'valor': 'total_creditos'})
    )


def calcular_total_debitos(transacoes_df):
    """
    Calcula o total de débitos por cliente.

    Args:
        transacoes_df (pandas.DataFrame): DataFrame de transações.

    Returns:
        pandas.DataFrame: Totais de débito por cliente.
    """
    return (
        transacoes_df[transacoes_df['tipo'] == 'debito']
        .groupby('cliente')['valor']
        .sum()
        .reset_index()
        .rename(columns={'valor': 'total_debitos'})
    )

def merge_left(df1, df2, campo_chave):
    """
    Realiza merge do tipo LEFT entre dois DataFrames.

    Args:
        df1 (pandas.DataFrame): DataFrame principal.
        df2 (pandas.DataFrame): DataFrame secundário.
        campo_chave (str): Campo utilizado no merge.

    Returns:
        pandas.DataFrame: DataFrame consolidado.
    """
    return pd.merge(df1, df2, on=campo_chave, how='left')

def preencher_nulos(df, valor=0):
    """
    Preenche valores nulos do DataFrame.

    Args:
        df (pandas.DataFrame): DataFrame alvo.
        valor (int | float): Valor utilizado no preenchimento.

    Returns:
        pandas.DataFrame: DataFrame sem valores nulos.
    """
    return df.fillna(valor)

def calcular_saldo_final(df):
    """
    Calcula o saldo final dos clientes.

    saldo_final =
    saldo_inicial + total_creditos + total_debitos

    Args:
        df (pandas.DataFrame): DataFrame consolidado.

    Returns:
        pandas.DataFrame: DataFrame atualizado.
    """
    df['saldo_final'] = (
        df['saldo_inicial']
        + df['total_creditos']
        + df['total_debitos']
    )
    return df

def gerar_relatorio_final(df):
    """
    Seleciona as colunas finais do relatório.

    Args:
        df (pandas.DataFrame): DataFrame consolidado.

    Returns:
        pandas.DataFrame: Relatório final.
    """
    return df[
        [
            'cliente',
            'saldo_inicial',
            'total_creditos',
            'total_debitos',
            'saldo_final'
        ]
    ]

def ordenar_por_saldo(df):
    """
    Ordena o relatório por saldo final decrescente.

    Args:
        df (pandas.DataFrame): Relatório final.

    Returns:
        pandas.DataFrame: Relatório ordenado.
    """
    return df.sort_values(
        by='saldo_final',
        ascending=False
    )

def gerar_arquivo_csv(df, nome_arquivo):
    """
    Exporta o relatório para CSV.

    Args:
        df (pandas.DataFrame): Relatório final.
        nome_arquivo (str): Nome do arquivo CSV.
    """
    df.to_csv(nome_arquivo, index=False)

# corpo principal
if __name__ == "__main__":
    main()