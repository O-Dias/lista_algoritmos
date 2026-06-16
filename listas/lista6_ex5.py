A = []
B = []

print('Lista A')

for i in range(6):
    valor = float(input('Digite um valor: '))
    A.append(valor)

print('Lista B')

for i in range(6):
    valor = float(input('Digite um valor: '))
    B.append(valor)

for i in range(6):
    A[i] = A[i] + B[i]

print('Lista A depoid da soma:')

for i in range(6):
    print(A[i])