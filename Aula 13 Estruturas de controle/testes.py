for c in range(1, 6): #ele conta de 1 até 6, ou seja, não considera o 6 (conta a partir de 1 e para em 5 pq o 6 é o final)
    print(c)
print("Fim") 

for c in range(6, 0, -1): #ele conta de 6 até 1, ao contrário (0 em vez do 1 é por conta da contagem explicada anteriormente)
   print(c)
print("Fim") 

# Exemplo de input para contagem 

n = int(input("Digite um número inteiro qualquer: "))
for c in range(0, n+1):
    print(c)
print("Fim")

# Exemplo de contagem pulando passos

i = int(input("Início: "))
f = int(input("Fim: "))
p = int(input("Passos; "))
for c in range(1, f+1, p):
    print(c)
print("FIM")

# Solicitando input mais de uma vez

for c in range(0, 3):
    n = int(input("Digite um número inteiro qualquer: "))
print("Fim")

# Solicitando input mais de uma vez e somando números escolhidos

s = 0 
for c in range(0, 4):
    n = int(input("Digite um número inteiro qualquer: "))
    s += n 
print(f"O somatório de todos os valores foi {s}")
