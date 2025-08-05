nome_do_arquivo = "2025-07-29\\exemplo.txt"
#ADICIONANDO A UM ARQUIVO
with open (nome_do_arquivo, "a") as arquivo:
    arquivo.write("Linha adicionada ao final do arquivo.\n")
