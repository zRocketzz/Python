# Esse desafio é Somar e mostrar dois valores. Por exemplo: "A soma entre 1 e 3 é 4."

print('--' * 8)
print('  DESAFIO 03')
print('--' * 8)

n1 = int(input('\033[1;30;42mDigite o \033[33mprimeiro número\033[m:'))
n2 = int(input('Digite o segundo número: '))

n3 = n1 + n2

print('A soma entre {} e {} é {}.' .format(n1, n2, n3))