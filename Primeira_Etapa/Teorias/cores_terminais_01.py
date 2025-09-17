""" 1- Escape Sequence ANSI:
° São sequências especiaisde caracteres que começam com \033[m (ou \x1b[)
seguidas por códigos que controlam cor, estilo (negrito, sublinhado, etc.), fundo, etc.
° Exemplo típico: \033[31m para texto vermelho; \033[0m para "resetar" para configuração
padrão.

2- Códigos de texto e fundo:
° Texto: Definir cor do texto (vermelho, verde, amarelo, azul, etc).
° Fundo: Definir cor do fundo também, para dar contraste.
° Possivelmente estilos como negrito ou destacar.

3- Resetar Estilo:
° Importante usar o código que volta ao normal (reset) depois de usar cor ou estilo, 
para que o resto do texto impresso no terminal não fique "contaminado" pelos estilos.
° Normalmente é  \033[0m.

4- Aplicações práticas:
° Tornar mensagens mais visuais (erros em vermelho, avisos em amarelo, sucesso em verde etc.).
° Melhora leitura e destaque em programas que rodam no terminal. """

red = "\033[31m"
green = "\033[32m"
reset = "\033[0m"

print(f"{red}ERRO:{reset} algo deu errado! ")