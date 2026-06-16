n = int(input('Digite a quantidade de números: '))

soma_pares = 0
soma_impares = 0
quantidade_pares = 0
quantidade_impares = 0

for i in range(n):
    numero = int(input('Digite um número: '))

    if numero % 2 == 0:
        soma_pares += numero
        quantidade_pares += 1
    else:
        soma_impares += numero
        quantidade_impares += 1

print('Soma dos números pares:', soma_pares)
print('Quantidade de números pares:', quantidade_pares)

print('Soma dos números ímpares:', soma_impares)
print('Quantidade de números ímpares:', quantidade_impares)