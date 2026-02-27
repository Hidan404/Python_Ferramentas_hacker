import requests
import sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urljoin


class ForcaBrutaWeb:

    def __init__(self):
        # URL passada via argumento
        self.url_base = sys.argv[1]

        # Garante que termina com "/"
        if not self.url_base.endswith("/"):
            self.url_base += "/"

        # Caminho da wordlist
        self.lista_palavras = self.obter_caminho_wordlist()

        # Sessão reutilizável (mais rápida)
        self.sessao = requests.Session()
        self.sessao.headers.update({
            "User-Agent": "Mozilla/5.0"
        })

        # Controle de recursividade
        self.profundidade_maxima = 2

        # Guarda diretórios já visitados (evita loop infinito)
        self.diretorios_visitados = set()

    def obter_caminho_wordlist(self):
        return Path(__file__).parent.resolve() / "directory_only_one.small.txt"

    def verificar_url(self, caminho, url_atual=None, profundidade=0):
        # Se não for passada uma URL base, usa a principal
        if url_atual is None:
            url_atual = self.url_base

        # Monta a URL corretamente
        url_completa = urljoin(url_atual, caminho.strip())

        try:
            resposta = self.sessao.get(
                url_completa,
                timeout=5,
                allow_redirects=False
            )

            # Se retornar código interessante
            if resposta.status_code in [200, 301, 302, 403]:
                print(f"[{resposta.status_code}] {url_completa}")

                # Verifica se é diretório
                eh_diretorio = (
                    url_completa.endswith("/") or
                    resposta.headers.get("Location", "").endswith("/")
                )

                # Se for diretório e ainda não atingiu profundidade máxima
                if eh_diretorio and profundidade < self.profundidade_maxima:

                    # Evita repetir diretórios
                    if url_completa not in self.diretorios_visitados:
                        self.diretorios_visitados.add(url_completa)

                        # Chama brute force dentro desse diretório
                        self.executar_forca_bruta(
                            url_completa + "/",
                            profundidade + 1
                        )

        except requests.RequestException:
            pass

    def executar_forca_bruta(self, url_base, profundidade):
        # Lê a wordlist
        with open(self.lista_palavras, "r") as arquivo:
            caminhos = arquivo.readlines()

        # Executa em paralelo
        with ThreadPoolExecutor(max_workers=10) as executor:
            for caminho in caminhos:
                executor.submit(
                    self.verificar_url,
                    caminho,
                    url_base,
                    profundidade
                )

    def iniciar(self):
        # Começa da raiz
        self.executar_forca_bruta(self.url_base, 0)


if __name__ == "__main__":
    ferramenta = ForcaBrutaWeb()
    ferramenta.iniciar()

                    