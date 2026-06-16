soma = 0
quantidade = 0

numero = float(input('Digite um número (ou -1 para encerrar): '))

maior = numero
menor = numero

while numero != -1:

    soma = soma + numero
    quantidade = quantidade + 1

    if numero > maior:
        maior = numero

    if numero < menor:
        menor = numero

    numero = float(input('Digite um número (ou -1 para encerrar): '))

media = soma / quantidade

print('Média:', media)
print('Maior número:', maior)
print('Menor número:', menor)