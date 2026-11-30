arquivo_entrada = input()
with open(arquivo_entrada, 'r') as Arq_in:
  pessoas = []
  while True:
    linha = Arq_in.readline()
    if linha == '':
      break
    
    pessoa = {}
    nome = ''
    telefone = ''
    for i in range(len(linha)):
      if linha[i].isalpha() or linha[i] == ' ':
        nome += linha[i]
    for i in range(len(linha)):
      if linha[i] == '(' or linha[i] == ')' or linha[i].isdigit() or linha[i] == '-' or linha[i] == ' ':
        telefone += linha[i] 
    pessoa['nome'] = nome.strip()
    pessoa['telefone'] = telefone.strip()
    pessoas.append(pessoa)
  pessoas_ord = []

  while len(pessoas) > 0:
    menor = pessoas[0]['nome']
    posicao = 0

    for i in range(len(pessoas)):
        if pessoas[i]['nome'] < menor:
            menor = pessoas[i]['nome']
            posicao = i

    pessoas_ord.append(pessoas[posicao])
    pessoas.pop(posicao)

for i in range(len(pessoas_ord)):
    print(pessoas_ord[i])
  
Arq_in.close()