# Deenvolva um programa que leia o primeiro termo e a razão de uma PA. 
# No final, mostre os 10 primeiros termos dessa progressão.

primeiro = int(input("Primeiro termo: "))
razao = int(input("Razão: "))

termo = primeiro

print("Os 10 primeiros termos da PA são:")
for contador in range(10):
    print(termo, end=" ")
    termo += razao
