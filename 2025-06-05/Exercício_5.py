idade_homem_1 = 0
idade_mulher_1 = 0
idade_grupo_media = 0
idade_homens = 0
idade_mulheres = 0
homem_cont = 0
cont_mulheres = 0
for i in range(5):
    idade = int(input("digite a idade: "))
    sexo = input("digite o sexo (M/F): ")
    if sexo.upper() == "M":
        idade_homens += idade
        homem_cont += 1
    elif sexo.upper() == "F":
        idade_mulheres += idade
        cont_mulheres += 1
        if i == 4:
            idade_mulher_1 = idade_mulheres / cont_mulheres
            idade_homem = idade_homens / homem_cont
            idade_grupo_media = (idade_homens + idade_mulheres) / (homem_cont)
            print(f"idade media das mulheres: {idade_mulher_1:.2f}")
            print(f"idade media dos homens: {idade_homem:.2f}")
            print(f"idade media do grupo: {idade_grupo_media/5:.2f}")
        else:
            continue