# Crie um programa que leia o ano de nascimento de sete pessoas.
# No final, mostre quantas pessoas ainda não atingiram a maioridade e quantas já são maiores
# Considere maioridade 21 anos

from datetime import date

ano_atual = date.today().year
maiores = 0
menores = 0

for pessoa in range(1, 8):
    ano_nascimento = int(input(f"Ano de nascimento da {pessoa}ª pessoa: "))
    idade = ano_atual - ano_nascimento

    if idade >= 21:
        maiores += 1
    else:
        menores += 1

print(f"{maiores} pessoa(s) já atingiram a maioridade.")
print(f"{menores} pessoa(s) ainda não atingiram a maioridade.")

