# Desenvolva um programa que leia seis números inteiros e mostre a soma apenas daqueles que forem pares.
# Se o valor digitado for ímpar, desconsidere-o.

somar = 0

for c in range(0, 6):
    n = int(input("Digite um número inteiro qualquer: "))

    if n % 2 == 0:
        somar += n

print(f"A soma dos números pares é {somar}")
