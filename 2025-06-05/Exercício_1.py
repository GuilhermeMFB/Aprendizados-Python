simbolo = str ("?}{)(:;,.^~`+-\|!@#$%¨&*_§<>")
vogal = str ("aeiou")
letra = str (input("Digite uma letra:"))
if letra in vogal:
    print("Você digitou uma vogal")
elif letra in simbolo:
    print("Você digitou um simbolo")
