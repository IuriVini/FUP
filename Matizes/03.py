n = int(input())
def funcao(n):
  mat = []
  for i in range(n):
    vetor = []
    for j in range(n):
      vetor.append(i * j)
    mat.append(vetor)
  return mat
m = funcao(n)
for i in range(len(m)):
    for j in range(len(m[i])):
        print(f"{m[i][j]} ", end="")
    print("")