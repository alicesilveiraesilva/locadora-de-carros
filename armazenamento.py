
import json
import os


# Caminho da pasta onde os dados serão armazenados
PASTA_DADOS = "dados"


def criar_pasta():
    """Cria a pasta de dados caso ela ainda não exista."""
    os.makedirs(PASTA_DADOS, exist_ok=True)


def salvar_dados(nome_arquivo, dados):
    """Salva uma lista de dados em um arquivo JSON."""
    criar_pasta()

    caminho = os.path.join(PASTA_DADOS, nome_arquivo)

    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, indent=4, ensure_ascii=False)


def carregar_dados(nome_arquivo):
    """Carrega os dados de um arquivo JSON."""
    criar_pasta()

    caminho = os.path.join(PASTA_DADOS, nome_arquivo)

    if not os.path.exists(caminho):
        return []

    with open(caminho, "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)
