livros = []
for i in range(5):
  livro = {}
  livro['titulo'] = input()
  livro['autor'] = input()
  livro['ano'] = int(input())
  livros.append(livro)
pesquisa = input()
for i in range(len(livros)):
  titulo = livros[i]['titulo']
  if pesquisa.lower() in titulo.lower():
    print(livros[i])