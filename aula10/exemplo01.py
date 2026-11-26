def calcula_bonus(v, s):
    b = v * 0.10
    s = s + b
    return b, s


# inicia o código
meta = 12000

venda = float(input('Informe a venda do vendador: R$ '))
salario = float(input('Informe o salário: R$ '))


if venda >= meta:
    # chama a função que vai calcular o bonus de 10%
    bonus, novo_salario = calcula_bonus(venda, salario)
    print(f'\nValor do bônus: R$ {bonus}')
    print(f'Salário com bônus: R$ {novo_salario}')

else:
    print('Sem bônus')
    print(f'Salário: R$ {salario}')