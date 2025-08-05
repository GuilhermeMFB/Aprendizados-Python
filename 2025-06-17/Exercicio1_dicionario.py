dicionario = {
    "maçã": "apple",
    "cachorro": "dog",
    "gato": "cat",
    "casa": "house",
    "carro": "car"
    }
palavra = input("Digite uma palavra: ")
if palavra in dicionario:
    print(f"A tradução de {palavra} é {dicionario[palavra]}")
else:
          print("Palavra não encontrada no dicionario")
          print("Fim do programa")
          
