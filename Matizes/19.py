import random
def funcao(m, n, s, par1, par2):
  random.seed(s)
  mat = []
  for i in range(m):
    vet = []
    for j in range(n):
      vet.append(random.randint(par1,par2))
    mat.append(vet)
  vetor = []
  for i in range(len(mat)):
    soma = 0
    Par = False
    for j in range(len(mat[0])):
      if i % 2 == 0 or i == 0:
        soma += mat[i][j]
        Par = True
      else:
        if mat[i][j] < 0 and mat[i][j] % 3 == 0:
          soma +=1
    if Par == True:
      vetor.append(soma/len(mat[0]))
    else:
      vetor.append(soma)
  return mat, vetor