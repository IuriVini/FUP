import random
def funcao(s, n):
  random.seed(s)
  mat = []
  for i in range(n):
    vet = []
    for j in range(n):
      vet.append(random.randint(1, 20))
    mat.append(vet)
  mat_triangulo = []
  for i in range(n):
    vet_triangulo = []
    for j in range(n):
      vet_triangulo.append(0)
    for j in range(i + 1):
      vet_triangulo[j] = mat[i][j]
    mat_triangulo.append(vet_triangulo)
  return mat, mat_triangulo