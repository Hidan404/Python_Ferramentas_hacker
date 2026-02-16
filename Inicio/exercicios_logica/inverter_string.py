palavra = input("Digite sua palavra: ")
palavra_invertida = ""

for i in palavra:
    palavra_invertida = i + palavra_invertida

print(palavra_invertida)    

palavra_invertida = palavra[::-1]
print(palavra_invertida)