vetor = []
for i in range(8):
  n = float(input())
  vetor.append(n)
x = int(input())
y = int(input())
soma = vetor[x] + vetor[y]
print(f'{soma:.2f}')