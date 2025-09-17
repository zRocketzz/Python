# Desenvolva um programa que leia duas notas de um aluno. Calcule e mostre a sua média.
print('-=-' * 6)
print('   DESAFIO 07')
print('-=-' * 6)

n1 = float(input('Digite a primeira nota do \033[4;36maluno\033[m: '))
n2 = float(input('Digite a segunda nota do \033[4;36maluno\033[m: '))

media = (n1 + n2) / 2 

print('A média do aluno foi é: \033[1;33m{:.1f}\033[m' .format(media))