import os
os.system('cls')

resposta = input("Tem aula de tarde? (s/n): ")

if resposta.lower() == "s":
    print("Estou fora")
if resposta.lower() == "n":
    print("Estou dentro")
else:
    print('resposta invalida')