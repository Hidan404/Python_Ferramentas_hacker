from cadastro import CadastarUsuario
import json
from pathlib import Path


class SalvarUsuarioJson():

    def __init__(self):
        self.cadastro = CadastarUsuario()
        self.caminho_arquivo = Path(__file__).parent.resolve() / "usuarios.json"

    def salvar_usuario(self):
        self.cadastro.adicionar_usuario()

        # Se o arquivo existir, lê os dados
        if self.caminho_arquivo.exists():
            with open(self.caminho_arquivo, "r", encoding="utf-8") as arquivo:
                try:
                    dados = json.load(arquivo)
                except json.JSONDecodeError:
                    dados = []
        else:
            dados = []

        # Adiciona novos usuários
        for id_usuario, obj_usuario in self.cadastro.usuarios.items():
            dados.append(obj_usuario.__dict__)

        # Salva tudo novamente
        with open(self.caminho_arquivo, "w", encoding="utf-8") as arquivo:
            json.dump(dados, arquivo, indent=4, ensure_ascii=False)



t = SalvarUsuarioJson()
t.salvar_usuario()            