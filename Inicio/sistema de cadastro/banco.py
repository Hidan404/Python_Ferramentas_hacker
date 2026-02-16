from cadastro import CadastarUsuario
import json
from pathlib import Path


class SalvarUsuarioJson():
    def __init__(self):
        self.cadastro = CadastarUsuario()
        self.caminho_arquivo = Path(__file__).parent.resolve() / "usuarios.json"
        
    def salvar_usuario(self):
        self.cadastro.adicionar_usuario()
        with open(self.caminho_arquivo, "w") as arquivo:
            json.dump({id_usuario: obj_usuario.__dict__ for id_usuario, obj_usuario in self.cadastro.usuarios.items()}, arquivo, indent=4)



s = SalvarUsuarioJson()
s.salvar_usuario()