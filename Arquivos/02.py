arquivo = input()
with open(arquivo, 'r') as Arquivo:
  contador = 0
  existe = False
  ultima_linha = ''
  while True:
    linha = Arquivo.read(1)
    if linha == '':
      break
    elif linha == '\n':
      contador += 1
    existe = True
    ultima_linha = linha
  if existe and ultima_linha != '\n':
    contador += 1
  print(contador) 
  Arquivo.close()