precos = []

preco = float(input('Digite o preço do produto: '))

while preco >= 0:
    precos.append(preco)

    preco = float(input('Digite o preço do produto: '))

valor_bruto = 0

for preco in precos:
    valor_bruto = valor_bruto + preco

quantidade = len(precos)

desconto = 0

if quantidade > 10:
    desconto = valor_bruto * 0.05

valor_final = valor_bruto - desconto

print('Quantidade de produtos:', quantidade)
print('Valor bruto:', valor_bruto)
print('Desconto:', desconto)
print('Valor final:', valor_final)