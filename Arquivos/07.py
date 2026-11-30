arquivo_1 = input()

with open(arquivo_1, 'r') as Arquivo_2:
  vogais = 'aeiouAEIOU'
  nova_palavra = ''
  while True:
    caractere = Arquivo_2.read(1)
    if caractere == '':
      break
    else:
      if caractere in vogais:
        nova_palavra += '*'
      else:
        nova_palavra += caractere
  print(nova_palavra)
