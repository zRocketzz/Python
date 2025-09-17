""" Fatiar uma string é selecionar apenas uma parte dela usando índices (posições dos caracteres).
    Em Python, os índices começam no 0.
    Exemplo"""
frase = 'Curso em Video Python'  # Sintaxe Geral
print(frase[0:])          # texto[início:fim:passo]
                          # início → posição onde começa o fatiamento (índice).
                          # fim → posição onde termina (mas não inclui esse índice).
                          # passo → de quantos em quantos caracteres vai "andar" (opcional).
                          # [0:5] → do índice 0 até 4
                          # [9:14] → do índice 9 até 13
                          # [:5] → início até 4
                          # [15:] → do 15 até o fim
                          # [::2] → pega tudo pulando de 2 em 2
                          # [::-1] → inverte a string