# Faça um programa que leia o nome de uma pessoa e mostre uma mensagem de boas-vindas.
print('-=-' * 5)
print('  DESAFIO 02')
print('-=-' * 5)

nome = str(input('Olá, digite aqui o seu nome\033[32m:\033[m '))
print('Que nome bonito! Prazer \033[4;34m{},\033[m me chamo \033[4P;32mChristian.\033[m' .format(nome))

print('Esse foi o fim do nosso desafio. Obrigado e até a próxima!')