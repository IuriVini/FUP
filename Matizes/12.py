def funcao(mat):
  mat_transposta = []
  for i in range(len(mat[0])):
    vet = []
    for j in range(len(mat)):
      vet.append(mat[j][i])
    mat_transposta.append(vet)
  return mat_transposta