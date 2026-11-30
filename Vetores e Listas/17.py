def funcao(x1,x2):
  novo_vetor = []
  for i in range(len(x1)):
    if x1[i] % x2 == 0:
      novo_vetor.append(x1[i])
  return novo_vetor