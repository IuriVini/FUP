def funcao(mat):
  soma = 0
  for i in range(len(mat)):
    for j in range(len(mat[0])):
      if mat[i][j] > 10:
        soma += 1
  return soma

      