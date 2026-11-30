cadastros = []
for i in range(5):
  cadastro = {}
  cadastro['nome'] = input("Nome: ")
  
  endereco = {}
  endereco['rua'] = input("Rua: ")
  endereco['bairro'] = input("Bairro: ")
  endereco['cidade'] = input("Cidade: ")
  endereco['estado'] = input("Estado: ")
  endereco['cep'] = input("CEP: ")
  
  cadastro['endereco'] = endereco
  cadastro['salario'] = float(input("Salario: "))
  cadastro['identidade'] = input("Identidade: ")
  cadastro['cpf'] = input("CPF: ")
  cadastro['civil'] = input("Estado Civil: ")
  cadastro['telefone'] = input("Telefone: ")
  cadastro['idade'] = int(input("Idade: "))
  cadastro['sexo'] = input("Sexo: ")
  cadastros.append(cadastro)

maior_idade = cadastros[0]['idade']
posicao = 0
for i in range(len(cadastros)):
  if maior_idade < cadastros[i]['idade']:
    maior_idade = cadastros[i]['idade']
    posicao = i
print("Pessoa com maior idade:")
print(cadastros[posicao])

print("Pessoas do sexo masculino:")
for i in range(len(cadastros)):
  if cadastros[i]['sexo'] == 'Masculino':
    print(cadastros[i])

print("Pessoas com salario maior que 1000:")
for i in range(len(cadastros)):
  if cadastros[i]['salario'] > 1000:
    print(cadastros[i])

identidade = input("Identidade: ")
for i in range(len(cadastros)):
  if identidade == cadastros[i]['identidade']:
    print(cadastros[i])