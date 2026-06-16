contador = 0

for i in range(5):
    numero = int(input('Digite um número para verificar se ele é maior que 100: '))
    
    if numero > 100:
        contador += 1

print(f'Você digitou {contador} número maiores que 100!')