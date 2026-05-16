import pandas as pd

def main():
    """
    Ponto de entrada do programa.

    Lê um arquivo CSV de transações, delega a leitura e a análise para
    `ler_csv` e exibe o relatório gerado por `gerar_relatorio`.
    """
    # arquivo de configuração
    nome_arquivo = "transacoes.csv"

    # obtem as informacoes do arquivo CSV
    resultado = ler_csv(nome_arquivo)

    if resultado:
        total_tipo, saldo_final = resultado
        gerar_relatorio(total_tipo, saldo_final)

def ler_csv(nome_arquivo):
    """
    Lê um arquivo CSV e retorna a contagem de transações por tipo e o saldo final por cliente.

    Args:
        nome_arquivo (str): Nome do arquivo CSV a ser lido.

    Returns:
        tuple: Tupla contendo a contagem de transações por tipo e o saldo final por cliente.
    """
    try:
        df = pd.read_csv(nome_arquivo)
        return df['tipo'].value_counts(), df.groupby('cliente')['valor'].sum()
    except FileNotFoundError:
        print(f"Arquivo '{nome_arquivo}' não encontrado.")
    except pd.errors.EmptyDataError:
        print(f"Arquivo '{nome_arquivo}' está vazio.")
    except pd.errors.ParserError:
        print(f"Erro ao analisar o arquivo '{nome_arquivo}'.")

def gerar_relatorio(total_tipo, saldo_final):
    """
    Exibe o relatório de transações e saldos por cliente.

    Args:
        total_tipo (pandas.Series): Contagem de transações por tipo.
        saldo_final (pandas.Series): Saldo final calculado por cliente.
    """
    print("Total de transações por tipo:")
    print(total_tipo)

    print("\nSaldo final por cliente:")
    print(saldo_final)

# corpo principal
if __name__ == "__main__":
    main()