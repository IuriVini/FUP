arquivo_entrada = input()
arquivo_out = input()
with open(arquivo_entrada, 'r') as Arq_in:
  cidades = []
  while True:
    linha = Arq_in.readline()
    if linha == '':
      break
    
    cidade = {}
    nome_cidade = ''
    populacao = ''
    for i in range(len(linha)):
      if linha[i].isdigit():
        populacao += linha[i]
      elif linha[i] != '\n' and linha[i] != '\t':
        nome_cidade += linha[i] 
    cidade['nome'] = nome_cidade
    cidade['habitantes'] = int(populacao)
    cidades.append(cidade)
  for i in range(len(cidades)):
    print(cidades[i])
    
Arq_in.close()

with open(arquivo_out, 'w') as Arq_out:
  maior_cidade = -1
  nome_maior = ''
  for i in range(len(cidades)):
    if cidades[i]['habitantes'] > maior_cidade:
      maior_cidade = cidades[i]['habitantes']
      nome_maior = cidades[i]['nome']
  Arq_out.write(nome_maior + '\t' + str(maior_cidade))
  Arq_out.close()
  
with open(arquivo_out, 'r') as saida:
  out = saida.readline()
  print(out)