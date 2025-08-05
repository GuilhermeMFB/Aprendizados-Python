supermercado = {
    "cafe": 15.00,
    "achocolatado": 10.00,
    "pao": 4.00,
    "Arroz": 10.00
    }
print("**"*30)
for chave,valor in supermercado.items():
    print (f"o {chave} custa R${valor:}")
    print ("**"*30)
    while True:
        produto = input ("Informe o produtoa ser pesquisado (escreva 'fim' para sair):")
        if produto == "fim":
            break
        if produto in supermercado:
            print (f"O produto {produto} custa R${supermercado[produto]}")
        else:
            print (f"O produto {produto} não foi encontrado")
