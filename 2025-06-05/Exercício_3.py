while True: 
    usuario= str (input("Crie um usuario:"))
    senha = str (input ("Agora crie uma senha:"))
    if senha == usuario:
        print("Senha invalida, tente novamente")
    else:
        print("Usuário cadastrado com sucesso")
        break




