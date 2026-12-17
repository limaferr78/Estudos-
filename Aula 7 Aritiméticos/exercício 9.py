#Faça um algoritimo que leia o salário de um funcionário e mostre seu novo salário, com 15% de aumento.

s1=float(input("Digite o salário do funcionário: "))
s2=s1+(s1*0.15)
print(f"O novo salário do funcionário com 15% de aumento é: R${s2:.2f}")