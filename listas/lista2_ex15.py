nota1 = int(input('Digite a primeira nota: '))
nota2 = int(input('Digite a segunda nota: '))
nota3 = int(input('Digite a terceira nota: '))

media = (nota1 + nota2 + nota3) / 3

if media < 3:
    print('Aluno reprovado!')
elif media < 7:
    print('Aluno de exame!')

    nota_exame = 12 - media

    print(f'A notam mínima para aprovação no exame é {nota_exame}')

else:
    print('Aluno aprovado!')