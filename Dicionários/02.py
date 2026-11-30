def economico(carros):
  autonomia = 0
  indice = 0
  for i in range(len(carros)):
    if carros[i]['autonomia'] > autonomia:
      autonomia = carros[i]['autonomia']
      indice = i
  return indice

carros = []
for i in range(5):
  carro = {}
  carro['modelo'] = input()
  carro['autonomia'] = float(input())
  carros.append(carro)

mais_economico = economico(carros)
print(f"Carro mais economico: {carros[mais_economico]['modelo']}")

for i in range(len(carros)):
  km = 0
  km = carros[i]['autonomia'] * 50
  print(f"Carro {carros[i]['modelo']} percorre {km:.2f} kms com 50 litros")

for i in range(len(carros)):
  litros = 0
  litros = 1000 / carros[i]['autonomia']
  print(F"Carro {carros[i]['modelo']} precisa de {litros:.2f} litros para percorrer 1000 kms")
