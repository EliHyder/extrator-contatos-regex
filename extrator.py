import re
import pandas as pd
import pathlib

def extrair_informacoes(caminho_arquivo):
    # Verifica se o arquivo existe
    caminho = pathlib.Path(caminho_arquivo)
    if not caminho.is_file():
        raise FileNotFoundError(f"O arquivo {caminho_arquivo} não foi encontrado.")

    # Lê o conteúdo do arquivo
    with open(caminho_arquivo, 'r', encoding='utf-8') as arquivo:
        conteudo = arquivo.read()

    return conteudo

def pegar_emails(conteudo):
    pardao = r"[\w\.-]+@[\w\.-]+"
    emails = re.findall(pardao, conteudo)
    return emails

def pegar_telefones(conteudo):
    pardao = r"\(\d{2}\) \d{4,5}-\d{4}"
    telefones = re.findall(pardao, conteudo)
    return telefones

conteudo = extrair_informacoes('teste.txt')
df_dados = pd.DataFrame({
    'emails': pegar_emails(conteudo),
    'telefones': pegar_telefones(conteudo)
})
print(df_dados)