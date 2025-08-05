num = int(input("Digite um número para treinar a tabuada: "))
acertos = 0
erros = 0
for i in range(1, 11):
    resposta = int(input(f"{num} x {i} = ? "))

    if resposta == num * i:
        print("Correto!")
        acertos += 1
    else:
        print(f"Que pena, você errou! O valor correto é {num * i}")
        erros += 1
print(f"Total de acertos: {acertos}")
print(f"Total de erros: {erros}")
