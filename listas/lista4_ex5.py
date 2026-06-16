def numero_perfeito(numero):
    soma = 0

    for i in range(1, numero):
        if numero % i == 0:
            soma = soma + i

    if soma == numero:
        return 1
    else:
        return 0

print(numero_perfeito(6))