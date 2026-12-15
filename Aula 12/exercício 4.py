# Faça um programa que leia o ano de nascimento de um jovem e informe, de acordo com sua idade:
# se ele ainda vai se alistar ao serviço militar
# se é a hora de se alistar
# se já passou do tempo do alistamento 
# Seu programa também deverá mostrar o tempo que falta ou que passou do prazo.

from datetime import date

nascimento = int(input("Digite o ano em que nasceu: "))
atual = date.today().year
idade = atual - nascimento

if idade <18:
    tmepo_faltante = 18 - idade
    print("Você ainda vai se alistar ao serviço militar.")
    print(f"Fatam {tempo_faltante} ano(s) para o alistamento.")
elif idade == 18:
    print("É hora de se alistar ao serviço militar!")
else:
    tempo_passado = idade - 18
    print("Já passou do tempo do alistamento.")
    print(f"Você deveria ter se alistado há {tempo_passado} ano(s).")