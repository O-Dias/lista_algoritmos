lado1 = int(input('Digite o tamanho do primeiro do lado do triângulo: '))
lado2 = int(input('Digite o tamanho do segundo do lado do triângulo: '))
lado3 = int(input('Digite o tamanho do terceiro do lado do triângulo: '))

if (lado1 + lado2 > lado3) and (lado2 + lado3 > lado1) and (lado1 + lado3 > lado2):
    print('É um triângulo!')

    if lado1 == lado2 == lado3:
        print('triângulo equilatero')

    elif lado1 == lado2 or lado2 == lado3 or lado3 == lado1:
        print('triângulo isoceles')

    else:
        print('triângulo escaleno')

else:
    print('Não é um triângulo!')
