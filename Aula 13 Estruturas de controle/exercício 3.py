# Faça um programa que calcule a soma entre todos os números ímpares que são múltimpos de três e que se encontram no intervalo de 1 até 500


soma = 0
quantidade = 0

for numero in range(1, 501):
    if numero % 3 == 0 and numero % 2 != 0:
        soma += numero
        quantidade += 1

print(f"A soma dos {quantidade} valores solicitados é {soma}")
