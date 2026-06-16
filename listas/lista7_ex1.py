nomes = []
medias = []

for i in range(5):
    nome = input('Digite o nome do aluno: ')
    media = float(input('Digite a média do aluno: '))

    nomes.append(nome)
    medias.append(media)

soma = 0

for media in medias:
    soma = soma + media

media_geral = soma / len(medias)

acima_media = 0

for i in range(5):
    print('Aluno:', nomes[i], '- Média:', medias[i])

    if medias[i] > media_geral:
        acima_media = acima_media + 1

print('Média geral da turma:', media_geral)
print('Alunos acima da média:', acima_media)