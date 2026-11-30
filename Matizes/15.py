def funcao(matA, matB):
  mat_mul = []
  for i in range(len(matA)):
    vet = []
    for j in range(len(matB [0])):
      multiplicacao = 0
      for k in range(len(matB)):
        multiplicacao += matA[i][k] * matB[k][j] 
      vet.append(multiplicacao)
    mat_mul.append(vet)
  return mat_mul