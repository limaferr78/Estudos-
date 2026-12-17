# Crie um programa que faça o computador jogar Jokenpô com você

from random import randint

print("Escolha sua jogada:")
print("1 - Pedra")
print("2 - Papel")
print("3 - Tesoura")

jogador = int(input("Sua jogada: "))
computador = randint(1, 3)

opcoes = {
    1: "Pedra",
    2: "Papel",
    3: "Tesoura"
}

if jogador not in opcoes:
    print("Jogada inválida!")
else:
    print(f"Você escolheu: {opcoes[jogador]}")
    print(f"O computador escolheu: {opcoes[computador]}")

    if jogador == computador:
        print("Empate!")

    elif (
        jogador == 1 and computador == 3
        or jogador == 2 and computador == 1
        or jogador == 3 and computador == 2
    ):
        print("Você venceu!")

    else:
        print("O computador venceu!")