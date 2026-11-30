vetor = []
for v in range(100):
  vetor.append(float(input("")))
codigo = 1
while codigo != 0:
  codigo = int(input(""))
  if codigo == 1:
    for i in range(100):
      print(vetor[i])
  elif codigo == 2:
    for i in range(99, -1, -1):
      print(vetor[i])
  else:
    if codigo == 0:
      break
    else:
      print("Codigo invalido")