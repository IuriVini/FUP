def maior_nota(alunos):
  maior = -1
  indice = -1
  for i in range(len(alunos)):
    nota_1 = alunos[i]['nota1']
    if nota_1 > maior:
      maior = nota_1
      indice = i
  return maior, indice

def medias(alunos):
  media_menor = 11
  media_maior = -1
  indice_m_maior = - 1
  indice_m_menor = -1
  for i in range(len(alunos)):
    soma = 0
    soma += alunos[i]['nota1'] + alunos[i]['nota2'] + alunos[i]['nota3']
    media = soma / 3
    if media > media_maior:
      media_maior = media
      indice_m_maior = i
    if media < media_menor:
      media_menor = media
      indice_m_menor = i
  return media_maior, media_menor, indice_m_menor, indice_m_maior

alunos = []
for i in range(5):
  matricula = int(input())
  nome = input()
  nota1 = float(input())
  nota2 = float(input())
  nota3 = float(input())
  notas = {'matricula' : matricula, 'nome' : nome, 'nota1' : nota1, 'nota2' : nota2, 'nota3' : nota3 }
  alunos.append(notas)

primeira_nota, indice = maior_nota(alunos)
maior_media, media_menor, indice_m_menor, indice_m_maior = medias(alunos)

print(f"Aluno {alunos[indice]['nome']} tem a maior nota1: {primeira_nota:.2f}")
print(f"Aluno {alunos[indice_m_maior]['nome']} tem a maior media: {maior_media:.2f}")
print(f"Aluno {alunos[indice_m_menor]['nome']} tem a menor media: {media_menor:.2f}")

for i in range(len(alunos)):
  soma = 0
  soma += alunos[i]['nota1'] + alunos[i]['nota2'] + alunos[i]['nota3']
  media = soma / 3
  if media >= 7:
    print(f"Aluno {alunos[i]['nome']} esta aprovado com media {media:.2f}")
  else:
    print(f"Aluno {alunos[i]['nome']} esta reprovado com media {media:.2f}")