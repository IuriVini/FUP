arquivo = open('arqu.txt', 'w')
while True:
  linha = input()
  if linha == '0':
    break
  else:
    arquivo.write(linha + '\n')
arquivo.close()

arquivo = open('arqu.txt', 'r')
c = arquivo.read()
print(c)
arquivo.close()