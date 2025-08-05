# Inicialização de variáveis
maior = None
menor = None
soma = 0

# Loop para ler 7 números inteiros
for i in range(7):
    numero = int(input(f"Digite o {i+1}º número inteiro: "))
    soma += numero

    if maior is None or numero > maior:
        maior = numero
    if menor is None or numero < menor:
        menor = numero

# Cálculo da média
media = soma / 7

# Resultados
print(f"\nMaior valor: {maior}")
print(f"Menor valor: {menor}")
print(f"Média dos valores: {media:.2f}")
