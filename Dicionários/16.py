vetor = []

for i in range(5):
  compromisso = {}
  data = {}
  compromisso['descricao'] = input("Descricao: ")
  data['dia'] = int(input("Dia: "))
  data['mes'] = int(input("Mes: "))
  data['ano'] = int(input("Ano: "))
  compromisso['data'] = data
  compromisso['ordenado'] = False
  vetor.append(compromisso)

while True:
  vetor_ord = []

  m = int(input())

  if m == 0:
    break

  a = int(input())

  quantidade = 0

for i in range(len(vetor)):
  if vetor[i]['data']['mes'] == m and vetor[i]['data']['ano'] == a:
    quantidade += 1

for i in range(quantidade):
        menor_dia = 999999
        posicao = -1

for j in range(len(vetor)):
  if vetor[j]['data']['mes'] == m and vetor[j]['data']['ano'] == a and vetor[j]['ordenado'] == False:
    if vetor[j]['data']['dia'] < menor_dia:
      menor_dia = vetor[j]['data']['dia']
      posicao = j

    if posicao != -1:
      vetor_ord.append(vetor[posicao])
for i in range(len(vetor_ord)):
  print(vetor_ord[i])
