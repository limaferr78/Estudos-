# Escreva um programa para aprovar o empréstimo bancário para a compra de uma casa. 
# O programa vai perguntar o valor da casa, o salário do comprador e em quantos anos ele vai pagar. 
# Calcule o valor da prestação mensal, sabendo que ela não pode exceder 30% do salário ou então o empréstimo será negado.

valor_casa = float(input("Qual o valor da casa? R$ "))
salario = float(input("Qual o salário do comprador? R$ "))
anos = int(input("Em quantos anos ele vai pagar? "))

parcelas = anos * 12
prestacao_mensal = valor_casa / parcelas
limite = salario * 0.30

print(f"\nValor da prestação mensal: R$ {prestacao_mensal:.2f}")
print(f"Limite de 30% do salário: R$ {limite:.2f}")

if prestacao_mensal <= limite:
    print("Empréstimo APROVADO.")
else:
    print("Empréstimo NEGADO.")

