# Rafaça o desafio 5 da aula 7, mostrando a tabuada de um número que o usuário escolher, só que agora utilizando um laço FOR.

n1 = int(input("Digite um número: "))

print(f"A tabuada do {n1} é: ")
for numero in range(1, 11):
    print(f"{n1} x {numero} = {n1 * numero}")