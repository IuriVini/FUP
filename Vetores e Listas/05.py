vetor = []
for i in range(10):
  n = float(input())
  vetor.append(n)
quandrado = []
for numero in vetor:
  quandrado.append(numero ** 2)
for i in vetor:
  print(f'{i:.2f}')
for i in quandrado:
  print(f'{i:.2f}')