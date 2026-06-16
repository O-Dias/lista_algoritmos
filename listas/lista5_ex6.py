def converter_tempo(segundos):
    horas = segundos // 3600
    minutos = (segundos % 3600) // 60
    segundos_restantes = segundos % 60

    print('Horas:', horas)
    print('Minutos:', minutos)
    print('Segundos:', segundos_restantes)

tempo = int(input('Digite o tempo em segundos: '))

converter_tempo(tempo)