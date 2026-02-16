import socket

class Cliente:
    def __init__(self):
        self.ip: str = "0.0.0.0"
        self.porta: int = 8080
        self.s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    def executar(self):
        self.s.connect((self.ip, self.porta))
        mensagem = self.s.recv(1024).decode()
       

        while True:
            print(self.s.recv(1024).decode())
            msg = input("Digite uma mensagem: ")
            msg+= "\n"

            self.s.send(msg.encode())



if __name__ == "__main__":
    c = Cliente()
    c.executar()