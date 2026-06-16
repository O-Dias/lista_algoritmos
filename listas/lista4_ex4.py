def baskara(a, b, c):
    delta = (b * b) - (4 * a * c)

    if delta < 0:
        print('Não é possível calcular as raízes reais')
    else:
        x1 = (-b + delta ** 0.5) / (2 * a)
        x2 = (-b - delta ** 0.5) / (2 * a)

        print('Raiz 1:', x1)
        print('Raiz 2:', x2)

baskara(1, -5, 6)