import socket
import sys
from pathlib import Path
import threading


class SubdominioBruteForce:
    def __init__(self):
        self.dominio = sys.argv[1]
        self.dados = socket.getaddrinfo(self.dominio,None,socket.AF_INET)
        self.arquivo = lambda: Path(__file__).parent / "shubs-subdomains.txt"
        self.subdominios_sem_repeticoes = set()

    def subdominios_encontrados(self):
            return Path(__file__).parent.resolve() / "subdominios-encontrados.txt"

    def executar_brute_force(self):
        with open(self.arquivo(), "r") as file:
            subdominios = file.readlines()

        for subdominio in subdominios:
            subdominio = subdominio.strip()
            subdominio_completo = f"{subdominio}.{self.dominio}"

            if subdominio_completo in self.subdominios_sem_repeticoes:
                continue

            try:
                endereco_ip = socket.gethostbyname(subdominio_completo)
                linha = f"{subdominio_completo} -> {endereco_ip}\n"

                print(f"[+] Encontrado: {subdominio_completo} -> {endereco_ip}")

                self.subdominios_sem_repeticoes.add(linha)
                with open(self.subdominios_encontrados(), "a", encoding="utf-8") as file:
                    file.write(linha)

            except socket.gaierror:
                pass 

if __name__ == "__main__":
    sub = SubdominioBruteForce()
    sub.executar_brute_force()
        