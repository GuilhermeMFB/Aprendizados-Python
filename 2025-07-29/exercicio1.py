nome_arquivo = '2025-07-29\\nomes.txt'

nome1 = input('Digite o primeiro nome: ')
nome2 = input('Digite o segundo nome: ')
nome3 = input('Digite o terceiro nome: ')

with open(nome_arquivo, 'a') as arquivo:
    arquivo.write(nome1 + '\n')
    arquivo.write(nome2 + '\n')
    arquivo.write(nome3 + '\n')

print('Nomes gravados com sucesso!')