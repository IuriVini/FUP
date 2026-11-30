def funcao(mat, n):
  anterior = 0
  linha = -1
  coluna = -1
  for i in range(len(mat)):
    for j in range(len(mat[0])):
      if n == mat[i][j]:
        if n != anterior:
          linha = i
          coluna = j
          anterior = n
  return linha, coluna      