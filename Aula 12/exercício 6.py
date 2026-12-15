# A Confederação Nacional de Natação precisa de um programa que leia um ano de nascimento de um atleta e mostre sua categoria, de acordo com a idade: 
# até 9 anos: mirim
# até 14 anos: infantil 
# até 19 anos: junior
# até 20 anos: sênior
# acima: master

from datetime import date

nascimento = int(input("Digite o ano em que nasceu: "))
atual = date.today().year
idade = atual - nascimento

if idade <9:
    print("Sua categoria é Mirim!")
elif idade <14:
    print("Sua categoria é Infantil!")
elif idade <19:
    print("Sua categoria é Junior!")
elif idade <20:
    print("Sua categoria é Sênior!")
else:
    print("Sua categoria é Master!")