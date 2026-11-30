def funcao(nome, palavra):
  arquivo = open(nome, 'r')
  contador = 0
  palavra = palavra.lower()

  while True:
    linha = arquivo.readline()
    if linha == '':
      break
    else:
      linha = linha.lower()
      for i in range(len(linha)):
        if linha[i:i + len(palavra)] == palavra:
          contador += 1
  arquivo.close()
  return contador