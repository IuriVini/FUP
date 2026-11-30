def funcao(matA, matB):
  mat_soma = []
  for i in range(len(matA)):
    vet = []
    for j in range(len(matA[0])):
      vet.append(matA[i][j] + matB[i][j])
    mat_soma.append(vet)
  return mat_soma  