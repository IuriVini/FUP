def funcao(vet):
  mat = []
  for j in range(len(vet[0])):
    soma = 0
    for i in range(len(vet)):
      soma += vet[i][j]
    mat.append(soma)
  return mat