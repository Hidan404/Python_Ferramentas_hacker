import socket
import sys
import threading
import os


class ServidorUDPeTCP:
    def __init__(self, host: str = "0.0.0.0",port: int = 8080):
        self.porta = int(sys.argv[1])
        self.s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.host = host
        self.port = port
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.bind((self.host, self.port))
        self.server_socket.listen(5)
        self.servidor_tcp =  f"Servidor TCP rodando em {self.host}:{self.port}"
       


    def handle_client(self, client_socket):
        while True:
            request = client_socket.recv(1024)

            if not request:
                print("Cliente desconectou")
                break

            print(f"Recebido: {request.decode('utf-8')}")

            mensagem = input("Digite a mensagem para enviar ao cliente: ")

            if mensagem.lower() == "sair":
                print("Encerrando conexão com cliente")
                break

            client_socket.send(mensagem.encode('utf-8'))

        client_socket.close()


    def executar(self):  
        self.s.bind(("0.0.0.0", self.porta))
        print(f"Aguardando conexão UDP 0.0.0.0 {self.porta}")  

        while True:
            dados, cliente = self.s.recvfrom(1024)

            print(f"{cliente} - {dados.decode()}")

            mensagem = input("Digite uma msg: ")

            self.s.sendto(mensagem.encode(), cliente)

    def start(self):
        while True:
            client_socket, addr = self.server_socket.accept()
            print(f"Conexão aceita de {addr}")
            client_handler = threading.Thread(target=self.handle_client, args=(client_socket,))
            client_handler.start()

def main():
    servidor = ServidorUDPeTCP()
    
    while True:
        try:
            escolha: str = input("Digite o tipo de servidor TCP/UDP: ").upper()

            if escolha == "TCP":
                print("Servidor TCP Iniciado...")
                servidor.start()
            elif escolha == "UDP":
                print("Servidor UDP iniciado...")
                servidor.executar()
            else:
                print("A opção que vc digitou não faz parte das opções TCP/UDP")    
        except Exception as e:
            print(f"Erro: {e}")  
        except KeyboardInterrupt:
            os.e   




if __name__ == "__main__":
    main()