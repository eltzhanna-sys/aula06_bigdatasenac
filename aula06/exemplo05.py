media_vendas = []
total_vendas = []

for i in range(3):
    print(f'vendedor{i+1}')

    qtd = int(input('informe quantas vendas: '))
    vendas = []

    for n in range(qtd):
        valor = float(input(f'Informe a venda {n+1}'))
        vendas.append(valor)

        #print(vendas)

        total = sum(vendas)
        media = total / qtd # total / len(vendas)

        total_vendas.append(total)
        total_vendas.append(media)


META = 1000
META_MINIMA = 700

print('\nRESULTADOS')
for i, media in enumerate(media_vendas):
    print(f'vendedor {i+1}')
    print(f'total vendido: R$ {total_vendas[i]}')
    print(f'Media das vendas: R$ {media:.2f}')
    
if media >= META:
    print(f'Meta de R$ {META} atingida')

elif media >= META_MINIMA:
    print(f'Meta de R$ {META_MINIMA} atingida')

    









