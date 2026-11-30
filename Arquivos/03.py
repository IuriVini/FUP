arquivo = input()
with open(arquivo, 'r') as Arquivo:
  vogais = 0
  while True:
    letra = Arquivo.read(1)
    if letra == '':
      break
    elif letra in "aeiouAEIOU":
      vogais += 1
  print(vogais)
  Arquivo.close()