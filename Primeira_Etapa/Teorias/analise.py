""" Na análise você examina ou investiga informações sobre essa string.
 Tem como descobrir: 1- O tamanho da string| 2- Contar quantas vezes aparece um caractere/palavra.
 3- Encontrar posição de algo| 4- verificar se existe dentro da string.
 Exemplo:""" 
frase = 'Curso em Video Python'    
print(len(frase))   # 1- Retorna quantos caracteres a string tem (incluindo espaços). Ex: 21
#Acima ele ira contar e informar o tamanho da string

print(frase.count('o')) # 2- Conta quantas vezes aparece o "o" → 3 
# Você também pode contar dentro de um fatiamento:
print(frase.count('0', 0, 13))  # Conta os "o" só entre os índices 0 e 12.
# Serve também para eliminar os espaços entre o conteúdo escrito.
# Exemplo print( - frase.count(' '))
 
print(frase.find('deo')) # 3- Mostra a posição onde começa "deo" → 11.
# Se não encontrar, retorna -1:
print(frase.find('Android')) # -1

print('Curso' in frase) # 4- Diz se ele existe ou não. TRUE
print('Android' in frase) # False """