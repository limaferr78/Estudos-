# Desenvolva uma lógica que leia o peso e a altura de uma pessoa, calcule seu IMC e mostre seu status, de acordo com a tabela abaixo:
# abaixo de 18.5: abaixo do peso 
# entre 18.5 e 25: peso ideal 
# 25 até 30: obrepeso 
# 30 até 40: obesidade 
# acima de 40: obesidade mórbida

peso = float(input("Digite seu peso: "))
altura = float(input("Digite sua altura: "))
calc = peso / altura ** 2 # O valor do IMC

if calc < 18.5:
    print("Está abaixo do peso")
    print(f"Seu IMC é: {calc:.2f}")
elif calc < 25:
    print("Está no peso ideal!")
    print(f"Seu IMC é: {calc:.2f}")
elif calc < 30:
    print("Está com sobrepeso")
    print(f"Seu IMC é: {calc:.2f}")
elif calc < 40:
    print("Está obeso")
    print(f"Seu IMC é: {calc:.2f}")
else:
    print("Obesidade mórbida, vai fazer uma academia meo")
    print(f"Seu IMC é: {calc:.2f}")
