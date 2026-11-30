def funcao(v1, v2):
  v3 = []
  for i in range(len(v1)):
    repete = False
    for numero in v3:
      if numero == v1[i]:
        repete = True
    if repete == False:
      v3.append(v1[i])
  for i in range(len(v2)):
    repete = False
    for numero in v3:
      if numero == v2[i]:
        repete = True
    if repete == False:
      v3.append(v2[i])
  return v3