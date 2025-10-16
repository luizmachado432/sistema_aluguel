# database.py
import json
import os

ARQUIVOS = {
    "usuarios": "usuarios.json",
    "imoveis": "imoveis.json",
    "reservas": "reservas.json",
    "avaliacoes": "avaliacoes.json"
}

def carregar_dados():
    """Carrega todos os dados dos arquivos JSON para a memória."""
    dados = {}
    for nome, arquivo in ARQUIVOS.items():
        if not os.path.exists(arquivo):
            with open(arquivo, 'w', encoding='utf-8') as f:
                json.dump([], f)
        
        with open(arquivo, 'r', encoding='utf-8') as f:
            try:
                dados[nome] = json.load(f)
            except json.JSONDecodeError:
                # se deu algum problema inicia com uma lista vazia
                dados[nome] = []
    return dados


def salvar_dados(dados):
    """
    Salva os dados (que já são uma lista de dicionários) nos arquivos JSON.
    """
    for nome, lista_de_dicionarios in dados.items():
        arquivo_path = ARQUIVOS[nome]
        with open(arquivo_path, 'w', encoding='utf-8') as f:
            # A variável 'lista_de_dicionarios' criada no loop 'for' é usada aqui.
            json.dump(lista_de_dicionarios, f, indent=4, ensure_ascii=False)