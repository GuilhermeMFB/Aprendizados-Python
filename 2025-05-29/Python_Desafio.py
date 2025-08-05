idade = int(input("Digite a sua idade: "))

while True:
    pergunta = input("Você pode dirigir?: ").lower()

    if idade < 18 and pergunta == "sim":
        print("Resposta incorreta, tente novamente")
    elif idade >= 18 and pergunta == "não":
        print("Você respondeu errado, tente novamente")
    else:
        print("Resposta correta!")
        break