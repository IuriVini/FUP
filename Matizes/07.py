def funcao(m, n):
  mat = []
  for i in range(m):
    vet = []
    for j in range(n):
      if i < j:
        vet.append(2 * i + 7 * j - 2)
      elif i > j:
        vet.append(4 * (i**3) - 5*(j**2) +1)
      else:
        vet.append(3 * (i**2) - 1)
    mat.append(vet)
  return mat