def funcao(v1, v2):
  v3 = []
  for i in range(len(v1)):
    diferenca = True
    repete = False
    for c in range(len(v2)):
      if v1[i] == v2[c]:
        diferenca = False
    for numero in v3:
      if numero == v1[i]:
        repete = True
    if diferenca == True and repete == False:
      v3.append(v1[i])
  return v3