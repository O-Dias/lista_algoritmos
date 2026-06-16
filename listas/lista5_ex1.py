def celsius_para_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32

def metros_para_centimetros(metros):
    return metros * 100

opcao = 0

while opcao != 3:
    print('1 - Celsius para Fahrenheit')
    print('2 - Metros para Centímetros')
    print('3 - Sair')

    opcao = int(input('Escolha uma opção: '))

    if opcao == 1:
        celsius = float(input('Digite a temperatura em Celsius: '))
        print('Resultado:', celsius_para_fahrenheit(celsius))

    elif opcao == 2:
        metros = float(input('Digite o valor em metros: '))
        print('Resultado:', metros_para_centimetros(metros))

    elif opcao == 3:
        print('Programa encerrado')

    else:
        print('Opção inválida')