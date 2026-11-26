def calcula_excesso(q, m, p):
    e = (p - q) * m
    return e


quilo = 100
multa = 4

peso = float(input('Informe a quantidade de peixes em quilos: KG '))

if peso > quilo:
    peso_excesso = calcula_excesso(quilo, multa, peso)
    print(f'\nO valor total a pagar é: R$ {peso_excesso}')

else:
    print('Sem excesso!')