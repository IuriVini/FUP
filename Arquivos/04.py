arquivo = input()
with open(arquivo, 'r') as Arquivo:
  vogais = 0
  consoantes = 0
  while True:
    letra = Arquivo.read(1)
    if letra == '':
      break
    elif letra.lower() in "aeiou":
      vogais += 1
    elif letra.lower() in "bcdfghjklmnpqrstvwxyz":
      consoantes += 1
  print(vogais)
  print(consoantes)
  Arquivo.close()