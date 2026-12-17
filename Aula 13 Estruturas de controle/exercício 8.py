# Crie um programa que leia uma frase qualquer e diga se elea é um palíndromo, desconsiderando os espaços

# EX: 
# apos a sopa
# a sacada da casa
# a torre da derrota
# o lobo ama o bolo
# anotaram a data da maratona

frase = input("Digite uma frase: ")

frase_sem_espacos = "".join(frase.split()).lower()
frase_invertida = frase_sem_espacos[::-1]

if frase_sem_espacos == frase_invertida:
    print("A frase é um palíndromo.")
else:
    print("A frase não é um palíndromo.")


