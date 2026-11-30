alunos_aprovados = []
alunos_reprovados = []
for i in range(10):
  aluno = {}
  aluno['nome'] = input()
  aluno['matricula'] = int(input())
  aluno['media'] = float(input())
  if aluno['media'] >= 5:
    alunos_aprovados.append(aluno)
  else:
    alunos_reprovados.append(aluno)
    
for i in range(len(alunos_aprovados)):
  print(alunos_aprovados[i])
for i in range(len(alunos_reprovados)):
  print(alunos_reprovados[i])