vetor = []
for i in range(10):
  n = int(input())
  vetor.append(n)
menor = n
maior = n
for numero in vetor:
  if numero < menor:
    menor = numero
  elif numero > maior:
    maior = numero
print(maior)
print(menor)