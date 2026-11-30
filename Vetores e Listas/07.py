vetor = []
for i in range(15):
  n = int(input())
  vetor.append(n)
soma = 0
for numero in vetor:
  if numero % 2 == 0:
    soma += 1
print(soma)
for numero in vetor:
  if numero % 2 == 0:
    print(numero)