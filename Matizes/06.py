def funcao(mat1, mat2):
  mat_maior = []
  for i in range(len(mat1)):
    vet = []
    for j in range(len(mat1[0])):
      if mat1[i][j] > mat2[i][j]:
        vet.append(mat1[i][j])
      else:
        vet.append(mat2[i][j])
    mat_maior.append(vet)
  return mat_maior