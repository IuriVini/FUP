def soma(vet):
  somax = vet[0]['x'] + vet[1]['x']
  somay = vet[0]['y'] + vet[1]['y']
  somaz = vet[0]['z'] + vet[1]['z']
  soma_vet ={'x': somax, 'y' : somay, 'z': somaz}
  return soma_vet
    
vet = []
for i in range(2):
  x = float(input())
  y = float(input())
  z = float(input())
  trid = {'x' : x, 'y': y, 'z': z}
  vet.append(trid)

soma_dos_vetores = soma(vet)
print(soma_dos_vetores)
