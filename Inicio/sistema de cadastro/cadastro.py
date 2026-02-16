from datetime import datetime


class Usuario():
    def __init__(self, id, nome, idade, cpf, telefone, data_cadastro):
        self.id: int = id
        self.nome: str = nome 
        self.idade: int = idade
        self.cpf: str = cpf
        self.telefone: str = telefone
        self.data_cadastro: datetime = data_cadastro

    def __repr__(self):
        return f"{self.id} | {self.nome} | {self.idade} | {self.cpf} | {self.telefone} | {self.data_cadastro}"    


class CadastarUsuario():
    def __init__(self):
        self.usuarios = {}
        self.proximo_id = 1

        

    def adicionar_usuario(self):
        try:
            print("====Sistema de Cadastro====")
            
            
            nome: str = input("Digite seu nome: ").capitalize()
            if not nome:
                print("Nao pode ser vazio")
                return
                
            idade: int = int(input("Digite sua idade: "))
            if not isinstance(idade, int):
                print(type(idade))
                return
                
            cpf: str = input("Digite seu cpf: ")
            telefone: str = input("Digite seu telefone: ")
            data_cadastro = datetime.now().strftime("%d/%m/%Y %H:%M")

            for cpf_ in self.usuarios:
                if cpf_ == cpf:
                    print("CPF ja existe")
                    return
                

            usuarios = Usuario(self.proximo_id, nome, idade,cpf, telefone, data_cadastro)   
            self.usuarios[self.proximo_id] = usuarios

            self.proximo_id+= 1

            print(self.usuarios)
            for id_usuario, obj_usuario in self.usuarios.items():
                print(f"ID: {id_usuario} | Dados: {obj_usuario}")



            return self.usuarios


        except Exception as e:    
            return f"Erro {e}"
        except ValueError:
            return f"Erro: precisar ser um numero"
        






