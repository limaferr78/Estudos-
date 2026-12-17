#Faça um algoritimo que leia o preço de um produto e mostre seu novo preço, com 5% de desconto.

p1=float(input("Digite o preço do produto: "))
p2=p1-(p1*0.05)
print(f"O novo preço do produto com 5% de desconto é: R${p2:.2f}")