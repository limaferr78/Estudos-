#Faça um programa que leia a largura e a altura de uma parede em metros, calcule a sua área e a quantidade de tinta necessária para pintá-la, sabendo que cada litro de tinta pinta uma área de 2 metros quadrados.

m1= float(input("Digite a largura da parede em metros: "))
m2= float(input("Digite a altura da parede em metros: "))
area = m1 * m2
tinta = area / 2
print(f"A área da parede é: {area:.2f} m².")
print(f"A quantidade de tinta necessária para pintar a parede é: {tinta:.2f} litros.")
    