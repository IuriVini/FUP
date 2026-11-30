arquivo = input()
with open(arquivo, 'r') as Arquivo:
  caractere = input()
  contador = 0
  while True:
    caractere_arquivo = Arquivo.read(1)
    if caractere_arquivo == '':
      break
    else:
      if caractere == caractere_arquivo:
        contador += 1
  print(contador)
  Arquivo.close()