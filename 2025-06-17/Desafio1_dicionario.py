contatos = {}

while True:
    nome = input("Digite o nome (fim para sair): ")
    if nome.lower() == "fim":
        break
    telefone = input("Telefone: ")
    email = input("E-mail: ")
    contatos[nome] = [telefone, email]
print("Lista de contatos:")
for nome, dados in contatos.items():
    telefone, email = dados
    print(f"Nome: {nome} | Telefone: {telefone} | E-mail: {email}")
