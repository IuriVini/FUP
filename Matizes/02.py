n = int(input())
def funcao(n):
  mat = []
  for i in range(n):
    linha = []
    for j in range(n):
      linha.append(0)
    linha[i] = 1
    mat.append(linha)
  return mat
m = funcao(n)
for i in range(len(m)):
    for j in range(len(m[i])):
        print(f"{m[i][j]} ", end="")
    print("")
