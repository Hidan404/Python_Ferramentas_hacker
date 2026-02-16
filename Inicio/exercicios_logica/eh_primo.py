from math import sqrt

def eh_primo(n):
    if n < 1:
        print(f"Não é primo {n}")
    elif n == 2 or n == 3:
        print(f"Numero é primo {n}")    
    else:
        raiz = sqrt(n)
        partida = 2
        primo = True
        while partida <= raiz:
            if n % partida == 0:
                primo = False
                print(f"{n} não e primo")
                break
            

            partida+= 1     
        if primo:
            print(f"{n} e primo")    


eh_primo(299)            