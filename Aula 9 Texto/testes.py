frase = "Curso em Vídeo Python"
print(frase[9]) # Imprime o caractere na posição 9 da string
print(frase[9:13]) # Imprime os caracteres da posição 9 até a posição 12 (13 não é incluído)
print(frase[9:21:2]) # Imprime os caracteres da posição 9 até a posição 20, de 2 em 2
print(frase[9::3]) # Imprime os caracteres da posição 9 até o final, de 3 em 3
print(frase[:5]) # Imprime os caracteres da posição 0 até a posição 4
print(frase[15:]) # Imprime os caracteres da posição 15 até o final
print(len(frase)) # Imprime o comprimento da string
print(frase.count("o")) # Conta quantas vezes a letra "o" aparece na string
print(frase.count("o", 0, 13)) # Conta quantas vezes a letra "o" aparece na string, do índice 0 até o índice 12
print(frase.find("deo")) # Retorna o índice da primeira ocorrência da substring "deo"
print(frase.find("Android")) # Retorna -1, pois a substring "Android" não está presente na string   
print("Curso" in frase) # Retorna True, pois a substring "Curso" está presente na string    
print(frase.replace("Python", "Android")) # Substitui a substring "Python" por "Android"    
print(frase.upper()) # Converte a string para maiúsculas
print(frase.lower()) # Converte a string para minúsculas
print(frase.capitalize()) # Converte a primeira letra da string para maiúscula
print(frase.title()) # Converte a primeira letra de cada palavra da string para maiúscula
print(frase.strip()) # Remove espaços em branco no início e no final da string
print(frase.rstrip()) # Remove espaços em branco no final da string
print(frase.lstrip()) # Remove espaços em branco no início da string
print(frase.split()) # Divide a string em uma lista de palavras
print(frase.split()[0]) # Imprime a primeira palavra da lista
print(frase.split()[2][3]) # Imprime o quarto caractere da terceira palavra
print("-".join(frase)) # Junta os caracteres da string com o separador "-"
print(frase.center(50)) # Centraliza a string em um campo de 50 caracteres
print(frase.center(50, "#")) # Centraliza a string em um campo de 50 caracteres, preenchendo com "#"
print(frase.ljust(50)) # Alinha a string à esquerda em um campo de 50 caracteres
print(frase.rjust(50)) # Alinha a string à direita em um campo de 50 caracteres
print(frase.zfill(50)) # Preenche a string com zeros à esquerda, até completar 50 caracteres
print(frase.isnumeric()) # Retorna False, pois a string não é numérica
print(frase.isalpha()) # Retorna False, pois a string contém espaços e caracteres não alfabéticos
print(frase.isalnum()) # Retorna False, pois a string contém espaços e caracteres não alfanuméricos
print(frase.isupper()) # Retorna False, pois a string não está em maiúsculas
print(frase.islower()) # Retorna False, pois a string não está em minúsculas
print(frase.istitle()) # Retorna True, pois a string está em formato de título
print(frase.isspace()) # Retorna False, pois a string não contém apenas espaços
print(frase.isdecimal()) # Retorna False, pois a string não é decimal
print(frase.isdigit()) # Retorna False, pois a string não é composta apenas por dígitos
print(frase.isidentifier()) # Retorna False, pois a string não é um identificador válido    