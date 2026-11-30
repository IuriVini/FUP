nome = input("")
vet = []
diferente = 0
for i in range(len(vet)):
  if vet[i] != vet[i + 1]:
    diferente += 1
print(diferente)