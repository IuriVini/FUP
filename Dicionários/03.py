alunos = int(input())
vet = []
for i in range(alunos):
  nome = input("")
  matricula = int(input())
  curso = input("")
  dic_alunos = {'nome': nome, 'matricula': matricula, 'curso' : curso}
  vet.append(dic_alunos)
for i in range(len(vet)):
  print(vet[i])