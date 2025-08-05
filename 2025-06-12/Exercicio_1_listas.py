numeros = []
while True:
    num = int(input('Digite um número (0 para sair): '))
    if num == 0:
        break
    numeros.append(num)
if numeros:
    soma = sum(numeros)
    multiplicacao = 1
    for n in numeros:
        multiplicacao *= n
    print(f'Lista de números: {numeros}')
    print(f'Soma dos números: {soma}')
    print(f'Multiplicação dos números: {multiplicacao}')
    print(f'Maior número: {max(numeros)}')
    print(f'Menor número: {min(numeros)}')
else:
    print("Nenhum número foi informado.")
