# Elabore um programa que calcule o valor a ser pago por um porduto, considerando o seu preço normal e condição de pagamento:
# à vista dinheiro/cheque: 10% de desconto
# à vista no cartão: 5% de desconto
# em até 2x no cartão: preço normal 
# 3x ou mais no cartão: 20% de juros

produto = float(input("Digite o preço do produto: R$ "))
print("Forma de pagamento:")
print("1 - À vista no dinheiro ou cheque")
print("2 - À vista no cartão")
print("3 - Em 2x no cartão")
print("4 - Em 3x ou mais no cartão")

opcao = int(input("Escolha uma opção: "))

if opcao == 1:
    valor = produto - produto * 0.10
    print(f"Desconto de 10%. Valor a pagar: R$ {valor:.2f}")

elif opcao == 2:
    valor = produto - produto * 0.05
    print(f"Desconto de 5%. Valor a pagar: R$ {valor:.2f}")

elif opcao == 3:
    valor = produto
    parcela = valor / 2
    print(f"Valor a pagar: R$ {valor:.2f}")
    print(f"2 parcelas de R$ {parcela:.2f}")

elif opcao == 4:
    valor = produto + produto * 0.20
    parcelas = int(input("Digite o número de parcelas: "))
    valor_parcela = valor / parcelas
    print(f"Juros de 20%. Valor a pagar: R$ {valor:.2f}")
    print(f"{parcelas} parcelas de R$ {valor_parcela:.2f}")

else:
    print("Opção inválida!")
