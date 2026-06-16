tipo_b = input('Digite qual o tipo de bilhete(unitario, duplo ou 10 viagens): ')
valor = float(input('Digite qual o valor pago: '))

if tipo_b == 'unitario':
    preco = 1.30

elif tipo_b == 'duplo':
    preco = 2.60

elif tipo_b == '10 viagens':
    preco = 12.00

else:
    print('Tipo de bilhete inválido')

quantidade = int(valor // preco)
troco = valor - (quantidade * preco)

print(f'Quantidade de bilhetes comprados: {quantidade}')
print(f'Troco: R$ {round(troco, 2)}')
