#Escreva um programa que pergunte o salário de um funcionário, calcule o valor do seu aumento e mostre o resultado.
#Para salários superiores a R$1.250,00, calcule um aumento de 10%. 
#Para os inferiores ou iguais, o aumento é de 15%.

salario = float(input("Digite o salário do funcionário: R$"))
if salario > 1250:
    aumento = salario * 0.10
    print(f"O aumento do salário é de R${aumento:.2f}")
    print(f"O novo salário é de R${salario + aumento:.2f}")
else:
    aumento = salario * 0.15
    print(f"O aumento do salário é de R${aumento:.2f}")
    print(f"O novo salário é de R${salario + aumento:.2f}")
