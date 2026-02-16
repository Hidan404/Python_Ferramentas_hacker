import socket
import sys

class OpenSocket():
    def __init__(self):
        self.dominio = sys.argv[1]
        self.dominio_formatado = self.dominio + "\r\n"
        self.controle = True

    def consultar_whois(self, servidor):
        resposta = ""

        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.connect((servidor, 43))
        sock.send(self.dominio_formatado.encode())

        while True:
            dados = sock.recv(4096)
            if not dados:
                break
            resposta += dados.decode(errors="ignore")

        sock.close()
        return resposta

    def executar(self):
        while self.controle:
            print("****Open Socket WHOIS****")
            escolha = input("Deseja executar? S/N = ")

            if escolha.upper() == "S":

                # 1️ consulta IANA primeiro logo
                resposta_iana = self.consultar_whois("whois.iana.org")
                print("\n--- RESPOSTA IANA ---\n")
                print(resposta_iana)

                # 2️ descobrir servidor correto
                if "refer:" in resposta_iana:
                    servidor = resposta_iana.split("refer:")[1].split("\n")[0].strip()

                    print(f"\nServidor WHOIS real: {servidor}\n")

                    resposta_final = self.consultar_whois(servidor)

                    print("\n--- WHOIS COMPLETO ---\n")
                    print(resposta_final)

            else:
                print("***Saindo***")
                self.controle = False


if __name__ == "__main__":
    OpenSocket().executar()
