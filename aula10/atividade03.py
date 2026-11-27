import random
import subprocess
from auxiliar.operacoes import soma, sub, multi, div

# def soma(num1, num2):
#     x = num1 + num2
#     return x
# def sub(num1, num2):
#     x = num1 - num2
#     return x
# def multi(num1, num2):
#     x = num1 * num2
#     return x
# def div(num1, num2):
#     x = num1 / num2
#     return x

subprocess.run('cls', shell=True) # limpar a tela

num1 = random.randint(10, 100)
num2 = random.randint(1, 10)
print(f'Número: {num1} e {num2}')


print('''
[1] - Soma
[2] - Sub
[3] - Multi
[4] - Div
''')

opcao = int(input('Informe a opção: '))

match opcao:
    case 1:
        resultado = soma(num1, num2)
    case 2:
        resultado = sub(num1, num2)
    case 3:
        resultado = multi(num1, num2)
    case 4:
        resultado = div(num1, num2)
    case _:
        resultado = 'Opção Inválida'
        print('Opção inválida!')

print(f'Resultado: {resultado}')