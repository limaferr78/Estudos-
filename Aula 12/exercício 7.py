# Refaça o desafio dos triângulos, acrescentando o recurso de mostrar que tipo de trângulo será formado:
# equlátero: todos os lados iguais
# isósceles: dois lados iguais
# escaleno: toos os lados diferentes 

a = float(input("Digite o comprimento da primeira reta: "))
b = float(input("Digite o comprimento da segunda reta: "))
c = float(input("Digite o comprimento da terceira reta: "))

if a < b + c and b < a + c and c < a + b:
    if a == b == c:
        print("O triângulo é Equilátero.")    
    elif a == b or a == c or b == c:
        print("O triângulo é Isósceles.")
    else:
        print("O triângulo é Escaleno.")
else:
    print("As retas não podem formar um triângulo.")