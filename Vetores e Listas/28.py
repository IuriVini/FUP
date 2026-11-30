vetor = []
while len(vetor) < 12:
  numero = int(input())
  existe = False
  for i in range(len(vetor)):
    if numero == vetor[i]:
      existe = True
  if existe:
    print(f'Numero {numero} ja existe, escreva outro')
  else:
    vetor.append(numero)
print(vetor)