votos = [1, 2, 3, 2, 2, 1, 3, 2, 1, 3, 2, 2, 3, 1, 2, 3, 2, 1, 3, 2]

ruim = 0
bom = 0
excelente = 0

for voto in votos:

    if voto == 1:
        ruim = ruim + 1

    elif voto == 2:
        bom = bom + 1

    elif voto == 3:
        excelente = excelente + 1

total = len(votos)

percentual_ruim = (ruim / total) * 100
percentual_bom = (bom / total) * 100
percentual_excelente = (excelente / total) * 100

print('Ruim:', ruim, 'votos -', percentual_ruim, '%')
print('Bom:', bom, 'votos -', percentual_bom, '%')
print('Excelente:', excelente, 'votos -', percentual_excelente, '%')

if ruim > bom and ruim > excelente:
    print('Avaliação vencedora: Ruim')

elif bom > ruim and bom > excelente:
    print('Avaliação vencedora: Bom')

else:
    print('Avaliação vencedora: Excelente')