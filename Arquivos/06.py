arquivo = input()
with open(arquivo, 'r') as Arquivo:
  letras = ['a', 'b', 'c','d', 'e', 'f','g' , 'h', 'i','j' , 'k','l' , 'm', 'n', 'o', 'p', 'q', 'r','s' , 't','u','v' ,'w', 'x','y' ,'z']
  letras_arquivo = []
  while True:
    caractere = Arquivo.read(1)
    if caractere == '':
      break
    else:
      letras_arquivo.append(caractere.lower())
  for i in range(len(letras)):
    contador = 0
    for j in range(len(letras_arquivo)):
      if letras[i] == letras_arquivo[j]:
        contador += 1
    print(f"{letras[i]}: {contador}")
        
    
  Arquivo.close()