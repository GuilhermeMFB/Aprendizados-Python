frutas = {}

for i in range(3):
    nome = input("Digite o nome da fruta: ")
    preco = float(input("Digite o preço da fruta: "))
    frutas[nome] = preco

print("\nLista de frutas cadastradas:")
for fruta, preco in frutas.items():
    print(f"{fruta}: R${preco}: por quilo")
