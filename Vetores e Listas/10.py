vetor = []
for i in range(20):
  n = int(input())
  if n < 0:
    vetor.append(0)
  else:
    vetor.append(n)
for i in vetor:
  print(i)