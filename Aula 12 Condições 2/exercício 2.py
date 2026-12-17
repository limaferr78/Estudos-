# Escreva um programa que leia um número inteiro qualquer e peça para o usuário escolher qual será a base de conversão:
# 1 para binário
# 2 para octal 
# 3 para hexadecimal

numero = int(input("Digite um número inteiro qualquer: "))
escolha = int(input(
    "Selecione uma base de conversão:\n"
    "1 - Binário\n" \
    "2 - Octal\n" \
    "3 - Hexadecimal\n" \
    "Sua escolha: "
))

if escolha == 1:
    resultado = bin(numero)
    base = "Binário"
elif escolha == 2:
    resultado = oct(numero)
    base = "Octal"
elif escolha == 3:
    resultado = hex(numero)
    base = "Hexadecimal"
else:
    print("Opção inválida!")
    resultado = None 

if resultado is not None:
    print(f"{numero} em {base} é {resultado}")