notas = []
for i in range(15):
  nota = float(input())
  notas.append(nota)
soma = 0
for nota in notas:
  soma += nota
media = soma / 15
print(f'{media:.2f}')