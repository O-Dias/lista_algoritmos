nota1 = int(input('Digite a primeira nota: '))
nota2 = int(input('Digite a segunda nota: '))
nota3 = int(input('Digite a terceira nota: '))

media = (nota1 + nota2 + nota3) / 3

if media >= 8:
    print('Conceito A')
elif media >= 7:
    print('Conceito B')
elif media >= 6:
    print('Conceito C')
elif media >= 5:
    print('Conceito D')
else:
    print('Conceito E')

print(media)