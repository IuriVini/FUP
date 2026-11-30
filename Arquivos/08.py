arquivo_1 = input()
arquivo_2 = input()
with open(arquivo_1, 'r') as Arquivo_1:
  conteudo = ""
  while True:
    caractere = Arquivo_1.read(1)
    if caractere == '':
      break
    else:
      conteudo += caractere
  print(conteudo, end='')
  conteudo_maiusculo = ""
  for i in range(len(conteudo)):
    conteudo_maiusculo += conteudo[i].upper()
  Arquivo_1.close()

with open(arquivo_2, 'w') as Arquivo_2:
  Arquivo_2.write(conteudo_maiusculo)

with open(arquivo_2, 'r') as Arquivo_2:
  saida = ""
  while True:
    caractere = Arquivo_2.read(1)
    if caractere == '':
      break
    else:
      saida += caractere
  print(saida, end='')