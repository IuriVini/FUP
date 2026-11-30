def funcao(v1,v2):
  novo_vetor = []
  for i in range(len(v1)):
    repetido = False
    existe = False
    for c in range(len(v2)):
      if v1[i] == v2[c]:
        repetido = True
    for numero in novo_vetor:
      if numero == v1[i]:
        existe = True
    if repetido == True and existe == False:
      novo_vetor.append(v1[i])      
      
  return novo_vetor