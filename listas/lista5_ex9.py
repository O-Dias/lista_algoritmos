soma_2_filhos = 0
qtd_2_filhos = 0

soma_sem_filhos = 0
qtd_sem_filhos = 0

soma_1_filho = 0
qtd_1_filho = 0

soma_geral = 0
total_pessoas = 0

continuar = 's'

while continuar == 's':

    nome = input('Digite o nome: ')
    salario = float(input('Digite o salário: '))
    filhos = int(input('Digite a quantidade de filhos: '))

    total_pessoas = total_pessoas + 1
    soma_geral = soma_geral + salario

    if filhos == 2:
        soma_2_filhos = soma_2_filhos + salario
        qtd_2_filhos = qtd_2_filhos + 1

    elif filhos == 1:
        soma_1_filho = soma_1_filho + salario
        qtd_1_filho = qtd_1_filho + 1

    elif filhos == 0:
        soma_sem_filhos = soma_sem_filhos + salario
        qtd_sem_filhos = qtd_sem_filhos + 1

    continuar = input('Deseja continuar? (s/n): ')

media_2_filhos = soma_2_filhos / qtd_2_filhos
media_sem_filhos = soma_sem_filhos / qtd_sem_filhos
media_1_filho = soma_1_filho / qtd_1_filho
media_geral = soma_geral / total_pessoas

print('Média de quem tem 2 filhos:', media_2_filhos)
print('Média de quem não tem filhos:', media_sem_filhos)

if media_1_filho > media_2_filhos:
    print('A maior média é a de quem tem 1 filho')
else:
    print('A maior média é a de quem tem 2 filhos')

print('Média geral:', media_geral)