#Crie um programa que leia quanto dinheiro uma pessoa tem na carteira e mostre quantos dólares ela pode comprar. Considere US$1,00 = R$5,68.

dinheiro = float(input("Quantos reais você tem na carteira? "))
dolar = dinheiro / 5.68
print('Com R${} você pode comprar US${:.2f}'.format(dinheiro, dolar))