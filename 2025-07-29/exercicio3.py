with open('2025-07-29\\nomes.txt', 'r') as arquivo:
    conteudo = arquivo.read()

with open('2025-07-29\\copia.txt', 'w') as arquivo:
    arquivo.write(conteudo)
