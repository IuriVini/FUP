x = int(input())
def funcao(x):
  if x == 0:
    return 0
  else:
    return int(input()) + funcao(x - 1)
  
