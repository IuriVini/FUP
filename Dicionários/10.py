lista = []
for i in range(5):
  nome = input()
  endereco = input()
  telefone = input()
  pessoa = {'nome': nome, 'endereco': endereco, 'telefone': telefone}
  lista.append(pessoa)

lista_ord = []

for i in range(len(lista)):
    menor = lista[0]
    for j in range(len(lista)):
        if lista[j]['nome'] < menor['nome']:
            menor = lista[j]
    lista_ord.append(menor)
    lista.remove(menor)

for i in range(len(lista_ord)):
  print(lista_ord[i])