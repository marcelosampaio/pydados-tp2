def main():
    """
    Executa o fluxo principal de gravação e leitura de transações.

    Cria um dicionário de transações de clientes, grava em arquivo e
    posteriormente lê e exibe o conteúdo.
    """
    transacoes = {
    "Ana Costa": [250.0, -100.0, 320.0],
    "Bruno Lima": [-50.0, 400.0, -10.0]
}
    # variáveis de configuração
    nome_arquivo = "extrato_sj90.txt"

    # gravar transações em arquivo
    gravar_arquivo(nome_arquivo, transacoes)

    # ler arquivo de transações
    ler_arquivo(nome_arquivo)
    
def gravar_arquivo(nome_arquivo, transacoes):
    """Grava as transações de clientes em um arquivo de texto.

    Args:
        nome_arquivo (str): Nome do arquivo a ser criado.
        transacoes (dict): Dicionário contendo cliente como chave e lista de transações como valor.
    """
    with open(nome_arquivo, 'w', encoding='utf-8', newline='\n') as arquivo:
        for transacao, valor in transacoes.items():
            arquivo.write(f"Cliente: {transacao} | Transações: {valor}\n")

def ler_arquivo(nome_arquivo):
    """
    Lê e exibe o conteúdo de um arquivo de transações.

    Args:
        nome_arquivo (str): Nome do arquivo a ser lido.
    """
    with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
        conteudo = arquivo.read()
        print(conteudo)

# corpo principal
if __name__ == "__main__":
    main()