# Faça um programa que leia um número inteiro e mostre o seu antecessor e seu sucessor.
print('-=-' * 5)
print('  DESAFIO 05')
print('-=-' *5)
from time import sleep

numero = int(input('Digite um número: ')) # Esse comando fará a pergunta e será interativo com o usuário.
suce = (numero + 1) # Aqui é o número + 1, para mostrar o sucessor.
ante = (numero - 1) # Aqui é o número - 1, para mostrar o antecessor.
print('Calculando resultado...')
sleep(1)

# Resultado
print('O número escolhido é \033[1;34m{}\033[m, o seu sucessor é \033[1;32m{}\033[m e seu antecessor é \033[1;31m{}\033[m' .format(numero, suce, ante))