vetor = []
for i in range(10):
  vetor.append(int(input()))
for i in range(10):
  numero = vetor[i]
  if numero < 0:
    numero *= -1
  primo = 0
  for p in range(1, numero + 1):
    if numero % p == 0:
      primo += 1
  if primo == 2:
    print(vetor[i])
    print(i)
      