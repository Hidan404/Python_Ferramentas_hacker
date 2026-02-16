import json
from pathlib import Path

dados = {}

def dados_usuario():
    while True:
        nome: str = input("Digite seu nome: ")
        idade: int = input("Digite sua idade: ")
        email: str = input("Digite seu email: ")

        escolha: str = input("Deseja salvar os dados? (s/n): ").lower()
        if escolha == 's':
            dados['nome'] = nome
            dados['idade'] = idade
            dados['email'] = email

        elif escolha == 'n':
            break

        return dados
    

def path_root() -> Path:
    return Path(__file__).parent.resolve() / "dados_usuario.json"


def saval_dados_json(dados: dict):
    with open(path_root(), 'w') as arquivo_json:
        json.dump(dados, arquivo_json, indent=4)
    print("Dados salvos com sucesso em 'dados_usuario.json'.")        


def ler_dados_json() -> dict:
    try:
        with open(path_root(), "r") as dados_json:
            return json.load(dados_json)
    except FileNotFoundError:
        print("Arquivo não encontrado.")
        return {}

if __name__ == "__main__":
    dados_coletados = dados_usuario()
    if dados_coletados:
        saval_dados_json(dados_coletados)
    else:
        print("Nenhum dado foi salvo.")

    print(ler_dados_json())    