# Crie um algoritmo que leia número e mostre o seu dobro, o triplo e a raiz quadrada.
print('=' * 13)
print(' DESAFIO 06')
print('=' * 13)
from time import sleep
print('\nEsse é o nosso \033[1;36m06\033[m desafio, \033[4;32mseja bem-vindo(a)!\033[m')

num = int(input('Digite um número e veja as operações: '))
print('Calculando...')
sleep(0.8)

# Calculo
dobro = num * 2
triplo = num * 3
raiz = num ** (1/2)
# Resultado

print('O seu número escolhido foi \033[1;33m{}\033[m, o seu dobro é \033[4;36m{}\033[m, o seu triplo é \033[4;32m{}\033[m e a raiz é \033[4;31m{:.2f}\033[m.' .format(num, dobro, triplo, raiz))
