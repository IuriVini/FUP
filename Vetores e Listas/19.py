def funcao(x1,x2):
  novo_vetor = []
  for i in range(len(x1)):
    if i % 2 == 0:
      novo_vetor.append(x1[i])
      novo_vetor.append(x2[i])
    else:
      novo_vetor.append(x1[i])
      novo_vetor.append(x2[i])
  return novo_vetor
  