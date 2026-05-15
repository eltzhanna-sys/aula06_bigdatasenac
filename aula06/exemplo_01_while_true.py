while True:
    print('python!')
    numero = int(input('Informe um numero: '))

    dobro = numero * 2
    triplo = numero * 3
    quadrado = numero * numero

    print(f' o dobro é {dobro}')
    print(f' o triplo é {triplo}')
    print(f'o quadrado é {quadrado}')

    #condição de parada
    resposta = input('\nQuer continuar? [S/N]: ').strip().upper()[0]
    print(resposta)
    if resposta == 'N':
        break
