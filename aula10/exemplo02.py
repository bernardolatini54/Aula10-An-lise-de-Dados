import random
import subprocess

def dobro(x):
    r = x * 2
    return r

def triplo(y):
    r = y * 3
    return r

def quadrado(q):
    r = q **2
    return r

subprocess.run('cls', shell=True)

valor = random.randint(1, 1000)
print(f'Número: {valor}')

print('''
[2] - Dobro
[3] - Triplo
[4] - Quadrado
''')

opcao = int(input('Informe a opção: '))

match opcao:
    case 2:
        resultado = dobro(valor)
       # print(f'O dobro é: {dobro_num}') 
    case 3:
        resultado = triplo(valor)
      #  print(f'O triplo é: {triplo_num}')
    case 4:
        resultado = quadrado(valor)
       # print(f'O quadrado é: {quadrado_num}')
    case _:
        resultado = 'Opção inválida'
        print('Opção inválida!')

print(f'Resultado: {resultado}')




# resultado = dobro(num)
# print(resultado)


# num2 = float(input('informe um número: '))
# resultado2 = triplo(num2)
# print(resultado2)


# num3 = float(input('Informe um número: '))
# resultado3 = quadrado(num3)
# print(resultado3)