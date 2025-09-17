""" Transformar uma string em Python significa alterar sua forma. 
    Seja mudando letras, removendo espaços, substituindo trechos etc.
    Exemplo: """
frase = 'Curso em Vídeo Python'
#         Mudança de maiúsculas/minúsculas.
print(frase.upper())      # Tudo em MAIÚSCULO.
print(frase.lower())      # Tudo em minúsculo.
print(frase.capitalize()) # Só a primeira letra em maiúscula.
print(frase.capi)
print(frase.title())      # Primeira letra de cada palavra em maiúscula.

#         Remoção de espaços extras.
print(frase.strip())      # Remove espaços do início ao fim.
print(frase.rstrip())     # Remove só  da direita (fim).
print(frase.lstrip())     # Remove só  da esquerda (início).

#         Substituição de palavras.
print(frase.replace("Python", "Android"))   # Curso em Vídeo Android