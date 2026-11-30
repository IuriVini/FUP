def funcao(mat):
  soma = 0
  for i in range(len(mat)):     
      soma += mat[i][len(mat) - 1 - i]
  return soma