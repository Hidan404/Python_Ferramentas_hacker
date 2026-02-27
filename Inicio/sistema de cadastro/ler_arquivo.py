from banco import SalvarUsuarioJson


class LerArquivo():
    def __init__(self):
        self.caminho_arquivo = SalvarUsuarioJson().caminho_arquivo

    def leitura(self):
        with open(self.caminho_arquivo, "r") as f:
            f = f.read()
              

teste = LerArquivo()
print(teste.caminho_arquivo)
teste.leitura()        