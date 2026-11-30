def primeiro_nome(pessoas, nome):
  pri_nome = []
  for i in range(len(pessoas)):
    if pessoas[i]['nome'].startswith(nome):
      pri_nome.append(pessoas[i])
  return pri_nome

def mes_nascimento(pessoas, mes):
  mes_nasc = []
  for i in range(len(pessoas)):
    if mes == pessoas[i]['nascimento']['mes']:
      mes_nasc.append(pessoas[i])
  return mes_nasc

def mes_dia_nascimento(pessoas, dia, mes):
  dia_e_mes = []
  for i in range(len(pessoas)):
    if dia == pessoas[i]['nascimento']['dia']:
      if mes == pessoas[i]['nascimento']['mes']:
        dia_e_mes.append(pessoas[i])
  return dia_e_mes

def dados_1(pessoas):
  dados = []
  for i in range(len(pessoas)):
    dados.append({
      'nome': pessoas[i]['nome'],
      'telefone': pessoas[i]['telefone'],
      'email': pessoas[i]['email']
    })
  return dados

def dados_2(pessoas):
  dados = []
  for i in range(len(pessoas)):
    dados.append(pessoas[i])
  return dados

pessoas = []
while True:
  print("1: Inserir uma pessoa")
  print("2: Buscar por primeiro nome")
  print("3: Buscar por mes de nascimento")
  print("4: Buscar por dia e mes de nascimento")
  print("5: Imprimir agenda")
  print("0: Sair")
  opcao = int(input("Opcao: "))
  if opcao == 0:
    break
  elif opcao == 1:
    pessoa = {}
    pessoa['nome'] = input("Nome: ")
    pessoa['email'] = input("E-mail: ")
    endereco = {}
    endereco['rua'] = input("Rua: ")
    endereco['numero'] = int(input("Numero: "))
    endereco['complemento'] = input("Complemento: ")
    endereco['bairro'] = input("Bairro: ")
    endereco['cep'] = input("CEP: ")
    endereco['cidade'] = input("Cidade: ")
    endereco['estado'] = input("Estado: ")
    endereco['pais'] = input("Pais: ")
    pessoa['endereco'] = endereco
    telefone = {}
    telefone['ddd'] = int(input("DDD: "))
    telefone['numero'] = input("Telefone: ")
    pessoa['telefone'] = telefone
    nascimento = {}
    nascimento['dia'] = int(input("Dia do nascimento: "))
    nascimento['mes'] = int(input("Mes do nascimento: "))
    nascimento['ano'] = int(input("Ano do nascimento: "))
    pessoa['nascimento'] = nascimento
    pessoa['observacao'] = input("Observacao: ")
    pessoas.append(pessoa)

  elif opcao == 2:
    nome = input("Primeiro nome: ")
    for p in primeiro_nome(pessoas, nome):
      print(p)

  elif opcao == 3:
    mes = int(input("Mes de nascimento: "))
    for p in mes_nascimento(pessoas, mes):
      print(p)

  elif opcao == 4:
    dia = int(input("Dia do nascimento: "))
    mes = int(input("Mes do nascimento: "))
    for p in mes_dia_nascimento(pessoas, dia, mes):
      print(p)

  elif opcao == 5:
    print("1: Imprimir apenas nome, telefone e email")
    print("2: Imprimir todos os dados")
    opcao_agenda = int(input("Opcao: "))
    if opcao_agenda == 1:
      for d in dados_1(pessoas):
        print(d)
    elif opcao_agenda == 2:
      for d in dados_2(pessoas):
        print(d)
    else:
      print("Opcao invalida")
  else:
    print("Opcao invalida")