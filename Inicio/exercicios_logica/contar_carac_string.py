def contar_carac_string(palavra: str) -> int:
    contador = 0
    for i in range(len(palavra)):
        contador+= 1

    print(contador)

contar_carac_string("Hidan")        

def contar_string(palavra):
    contador= 0
    letras_vezes = {}

    for i in palavra:
        if i not in letras_vezes:
            letras_vezes[i] = letras_vezes.get(i, 1) 
        else:
            letras_vezes[i] = letras_vezes.get(i,0) + 1

    print(letras_vezes)        

contar_string("papagaio")        

            
