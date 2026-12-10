# Aula 6 - Tipos primitivos e saída de dados

t1 = input('digite alguma coisa: ')
print('é numérico: ', t1.isnumeric())
print('é alfabético: ', t1.isalpha())
print('é alfanumérico: ', t1.isalnum())
print('está em maiúsculas: ', t1.isupper())
print('está em minúsculas: ', t1.islower())
print('está capitalizada: ', t1.istitle())
print('é um espaço: ', t1.isspace())
print('é decimal: ', t1.isdecimal())
print('é um dígito: ', t1.isdigit())
print('é um identificador: ', t1.isidentifier())
print('é imprimível: ', t1.isprintable())