def funcao(vetor):
  vetor_ord = [] 
  for i in range(len(vetor)):
    maior = vetor[i]
    menor = -1
    for j in range(len(vetor)):
      if maior > vetor[j]:
        vetor_ord.append(maior)
      if maior < vetor[j]:
        vetor_ord.clear()