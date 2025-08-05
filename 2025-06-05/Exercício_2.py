frase = str (input("Digite uma frase: "))
vogais = str ("aeiouAEIOU")
contador = 0
for letra in frase:
    if letra in vogais:
        contador += 1

print(f"A frase tem {contador} vogais.")

