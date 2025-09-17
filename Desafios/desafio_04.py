""" Faça um programa que leia algo pelo teclado e mostre na tela o seu tipo primitivo
e todas as informações possíveis sobre ele. """
print('=' * 12)
print(' DESAFIO 04')
print('=' * 12)

from time import sleep

a = input('Digite algo e vamos descobrir cada elemento: ')
sleep(1.2)
print('Processando...')
sleep(2.5)
print('O tipo primitivo desse valor é: ', type (a))
print('Só tem espaços? ', a.isspace())
print('É um número? ', a.isnumeric())
print('É alfabético? ', a.isalpha())
print('É alfanúmerico? ', a.isalnum())
print('Está em maiúsculas? ', a.isupper())
print('Está em minúsculas? ', a.islower())
print('Está capitalizada? ', a.istitle())
sleep(1)

print('\033[4;34;43mEspero que tenha gostado desse nosso desafio. Te encontro no próximo, obrigado e até logo!\033[m')