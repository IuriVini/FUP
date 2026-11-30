def funcao(x):
  soma_media = 0
  for nota in x:
    soma_media += nota
  media = soma_media / len(x)
  soma_desvio = 0
  for nota in x:
   soma_desvio += (nota - media) ** 2
  dp = (soma_desvio / len(x)) ** 0.5
  nota_baixa = 0
  for nota in x:
    if nota < 7.0:
      nota_baixa += 1
  return media , dp, nota_baixa