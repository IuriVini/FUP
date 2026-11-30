def funcao(mat):
  soma = 0
  for j in range(len(mat)):
    for i in range(j + 1, len(mat)):
      soma += mat[i][j]
  return soma