def funcao(x):
  novo_vetor = []
  for i in range(len(x)):
    repetido =  False
    for n in range(len(x)):
      if i !=  n:
        if x[i] == x[n]:
          repetido = True
    if repetido == False:
      novo_vetor.append(x[i])
  return novo_vetor