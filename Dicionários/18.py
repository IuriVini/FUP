produtos = []
for i in range(5):
  codigo = int(input())
  nome = input()
  preco = float(input())
  quantidade = int(input())
  produto = {'codigo': codigo, 'nome': nome, 'preco': preco, 'quantidade': quantidade}
  produtos.append(produto)

while True:
  for i in range(len(produtos)):
    print(produtos[i])
  cod_pedido = int(input())
  if cod_pedido == 0:
    break
  qnt_pedido = int(input())
  encontrou = False
  for i in range(len(produtos)):
    if cod_pedido == produtos[i]['codigo']:
      encontrou = True
      if qnt_pedido <= produtos[i]['quantidade']:
        produtos[i]['quantidade'] = produtos[i]['quantidade'] - qnt_pedido
      else:
        print("Impossivel atender ao pedido, produto sem estoque suficiente")
  if encontrou == False:
    print("Impossivel atender ao pedido, codigo nao encontrado")