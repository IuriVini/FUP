eletros = []
for i in range(5):
  nome = input()
  potencia = float(input())
  tempo = float(input())
  eletro = {'nome': nome, 'potencia': potencia, 'tempo': tempo}
  eletros.append(eletro)

t = int(input())
consumo_total = 0
for i in range(len(eletros)):
  consumo_total += eletros[i]['potencia'] * eletros[i]['tempo'] * t
print(f"{consumo_total:.2f}")
for i in range(len(eletros)):
  consumo_relativo = ((eletros[i]['potencia'] * eletros[i]['tempo'] * t) / consumo_total) * 100
  print(f"{eletros[i]['nome']}: {consumo_relativo:.2f}")