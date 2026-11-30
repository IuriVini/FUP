import random
seed = int(input())
random.seed(seed)
vet = []
soma = 0
negativos = 0
for i in range(12):
  numero = random.uniform(-10,10)
  vet.append(numero)
  if numero > 0:
    soma += numero
  else:
    negativos += 1
print(vet)
print(negativos)
print(f"{soma:.2f}")