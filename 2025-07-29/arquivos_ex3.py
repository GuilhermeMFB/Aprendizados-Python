nome_do_arquivo = "2025-07-29\\exemplo.txt"
#ABRINDO O ARQUIVO COMO SOMENTE LEITURA
with open(nome_do_arquivo,"r") as arquivo:
    #lendo o conteudo do arquivo
    conteudo = arquivo.read()
    #imprimindo o arquivo
    print (conteudo)
    