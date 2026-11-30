def funcao(mat):
  soma = 0
  for i in range(len(mat)):
    soma += mat[i][i]
  return soma