turma = int(input())
for i in range(turma):
  matricula = int(input())
  nome = input("")
  codigo = input("")
  nota1 = float(input())
  nota2 = float(input())
  media = (nota1 + (nota2 * 2)) / 3
  aluno = {'matricula': matricula, 'nome': nome, 'codigo': codigo, 'nota1': nota1, 'nota2': nota2, 'media': media}
  print(aluno)