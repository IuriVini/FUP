def funcao(mat):
  mat_div = []
  for i in range(len(mat)):
    maior = 0
    vet = []
    for j in range(len(mat[0])):
      if abs(mat[i][j]) > maior:
        maior = abs(mat[i][j])
    for j in range(len(mat[0])): 
      vet.append(mat[i][j] / maior)  
    mat_div.append(vet)
  return mat_div      