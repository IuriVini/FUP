def funcao(mat):
  soma = 0
  for i in range(len(mat)):
    for j in range(i+1, len(mat)):
      soma += mat[i][j]
  return soma