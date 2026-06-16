movimentacoes = []

valor = float(input('Digite um valor (0 para encerrar): '))

while valor != 0:
    movimentacoes.append(valor)

    valor = float(input('Digite um valor (0 para encerrar): '))

receitas = 0
despesas = 0

for valor in movimentacoes:

    if valor > 0:
        receitas = receitas + valor
    else:
        despesas = despesas + valor

saldo = receitas + despesas

print('Total arrecadado:', receitas)
print('Total gasto:', despesas)
print('Saldo final:', saldo)

if saldo > 0:
    print('Lucro')
elif saldo < 0:
    print('Prejuízo')
else:
    print('Empate')