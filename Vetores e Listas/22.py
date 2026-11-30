vetor = []
contador = 1
while len(vetor) < 100:
  if contador % 7 == 0 or contador % 10 == 7:
    contador += 1
  else:
    vetor.append(contador)
    contador += 1
print(vetor)