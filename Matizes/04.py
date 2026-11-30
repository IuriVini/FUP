def funcao(mat):
  maior = -10**10
  coluna = -1
  linha = -1
  for i in range(len(mat)):
    for j in range(len(mat[0])):
      if mat[i][j] > maior:
        maior = mat[i][j]
        linha = i
        coluna = j
  return maior, linha, coluna