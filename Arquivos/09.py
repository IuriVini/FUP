arquivo_1 = input()
with open(arquivo_1, 'r') as Arquivo_1:
  conteudo = ''
  while True:
    caractere = Arquivo_1.read(1)
    if caractere == '':
      break
    else:
      conteudo += caractere
  Arquivo_1.close()

arquivo_2 = input()
with open(arquivo_2, 'r') as Arquivo_2:
  conteudo_2 = ''
  while True:
    caractere_2 = Arquivo_2.read(1)
    if caractere_2 == '':
      break
    else:
      conteudo_2 += caractere_2
  Arquivo_2.close()

arquivo_3 = arquivo_1 + arquivo_2
with open(arquivo_3, 'w') as Arquivo_3:
  juntos = conteudo + conteudo_2
  Arquivo_3.write(juntos)
  Arquivo_3.close()
with open(arquivo_3, 'r') as Arquivo_3_1:
  saida = ''
  while True:
    letra = Arquivo_3_1.read(1)
    if letra == '':
      break
    else:
      saida += letra
  print(saida)
  Arquivo_3_1.close()