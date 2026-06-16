def verificar_numero(numero):
    if numero >= 0:
        return 1
    else:
        return -1

valor = int(input('Digite um valor: '))

print(verificar_numero(valor))