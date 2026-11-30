vetor = []
for i in range(10):
  n = int(input())
  vetor.append(n)
for i in range(10):
  for n in range (i + 1, 10):
    if vetor[i] == vetor[n]:
      print(vetor[n])