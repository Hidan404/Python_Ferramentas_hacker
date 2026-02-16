import socket
import sys
from pathlib import Path
import threading

class ArquivoPortas():
    def __init__(self):
        self.caminho = Path(__file__).parent.resolve() / "portas.txt"
        self.lista = []

    def tratar_arquivo(self):
        try:
            with open(self.caminho, "r") as f:
                for i in f.readlines():
                    linha = i.replace("\n", "")
                    porta = linha.split("\t")[1].split("/")[0]
                    self.lista.append(int(porta))

            return self.lista     
        except Exception as e:
            print(e)    

class CheckPort():
    def __init__(self):
        self.tempo = 0.5
        self.portas = ArquivoPortas()
        self.host = sys.argv[1]
        self.addr = self.resolucao_dns()
        
        
    def resolucao_dns(self):
        socket_ = socket.getaddrinfo(self.host, None)

        return socket_[2][4][0]
    
    def scan_porta(self, porta):
        
        socket_ = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        socket_.settimeout(self.tempo)

        resultado = socket_.connect_ex((self.addr, porta))

        if resultado == 0:
            print(f"Porta: {porta} Aberta")

        socket_.close()

    def main(self):
        try:
            portas = self.portas.tratar_arquivo()
            threads = []
            for porta in portas:
                t = threading.Thread(target=self.scan_porta, args=(porta,))
                t.start()
                threads.append(t)

            for te in threads:
                te.join()    

        except Exception as e:
            print(f"Erro: {e}")


if __name__ == "__main__":
    arquivo = ArquivoPortas()
    checar_porta = CheckPort()
    checar_porta.resolucao_dns()  
    checar_porta.main()   
         
