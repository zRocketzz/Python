# Esse desafio é Somar e mostrar dois valores. Por exemplo: "A soma entre 1 e 3 é 4."

print('--' * 8)
print('  DESAFIO 03')
print('--' * 8)

n1 = int(input('\033[1;30;42mDigite o \033[33mprimeiro número\033[m:'))
n2 = int(input('\033[1;30;43mDigite o \033[32msegundo número:\033[m '))

n3 = n1 + n2

print('\033[1;35;46mA soma entre \033[32m{}\033[46m e \033[33m{}\033[46m é \033[31m{}\033[m.' .format(n1 ,n2, n3,))