# Desenvolva um porgrama que leia o nome, idade e sexo de 4 pessoas. 
# No final do programa, mostre:

# A média de idade do grupo.
# Qual é o nome do homem mais velho.
# Quantas mulheres têm menos de 20 anos.

soma = 0
mais_velho = 0
nome_velho = ""
mulheres_menores = 0

for pessoa in range(1, 5):
    nome = input("Nome: ").strip()
    idade = int(input("Idade: "))
    sexo = input("Sexo [M/F]: ").upper()

    soma += idade

    if sexo == "M" and idade > mais_velho:
        mais_velho = idade
        nome_velho = nome

    if sexo == "F" and idade < 20:
        mulheres_menores += 1

print(f"Média de idade: {soma / 4:.1f} anos")
print(f"Homem mais velho: {nome_velho}")
print(f"Mulheres com menos de 20 anos: {mulheres_menores}")

