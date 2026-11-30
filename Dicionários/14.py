carros = []
for i in range(5):
    carro = {}
    carro['modelo'] = input()
    carro['ano'] = int(input())
    carro['preco'] = float(input())
    carros.append(carro)

p = float(input())
while p != 0:
  for i in range(len(carros)):
    if carros[i]['preco'] < p:
      print(carros[i])

  p = float(input())