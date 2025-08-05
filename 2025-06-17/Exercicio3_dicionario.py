alunos = {}
media = 0
for i in range (3):
    nome = input('Digite o nome do aluno: ')
    nota = float(input(f'Digite a nota do aluno {nome}: '))
    media += nota
    alunos[nome] = nota
print('Alunos e suas notas:')
for aluno, nota in alunos.items():
        print(f'Aluno: {aluno}, Nota: {nota}')
print (f"media da turma é: {media/3:.2f}")