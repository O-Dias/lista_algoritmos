A = []

for i in range(8):
    valor = int(input('Digite um valor: '))
    A.append(valor)

maior = A[0]

for i in range(8):
    if A[i] > maior:
        maior = A[i]

print('Maior valor da lista:', maior)