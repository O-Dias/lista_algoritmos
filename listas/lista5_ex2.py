def depositar(saldo, valor):
    if valor >= 0:
        saldo = saldo + valor
    else:
        print('Valor inválido')

    return saldo

def sacar(saldo, valor):
    if valor < 0:
        print('Valor inválido')

    elif valor > saldo:
        print('Saldo insuficiente')

    else:
        saldo = saldo - valor

    return saldo

saldo = 0

opcao = 0

while opcao != 4:
    print('1 - Ver saldo')
    print('2 - Depositar')
    print('3 - Sacar')
    print('4 - Sair')

    opcao = int(input('Escolha uma opção: '))

    if opcao == 1:
        print('Saldo: R$', saldo)

    elif opcao == 2:
        valor = float(input('Valor do depósito: '))
        saldo = depositar(saldo, valor)

    elif opcao == 3:
        valor = float(input('Valor do saque: '))
        saldo = sacar(saldo, valor)

    elif opcao == 4:
        print('Programa encerrado')

    else:
        print('Opção inválida')