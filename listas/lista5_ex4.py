def verificar_par(numero):
    if numero % 2 == 0:
        return 1
    else:
        return 0

valor = int(input('Digite um valor: '))

print(verificar_par(valor))