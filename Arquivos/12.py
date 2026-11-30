arquivo = input()

with open(arquivo, 'r') as Arquivo:
    letras = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i',
              'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r',
              's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

    letras_arquivo = []
    n_caractere = 0
    n_linha = 0
    n_palavras = 0
    dentro_palavra = False
    ultimo = ''

    while True:
        caractere = Arquivo.read(1)

        if caractere == '':
            break

        n_caractere += 1
        ultimo = caractere

        if caractere == '\n':
            n_linha += 1

        if caractere == ' ' or caractere == '\t' or caractere == '\n':
            dentro_palavra = False
        else:
            if dentro_palavra == False:
                n_palavras += 1
            dentro_palavra = True

        letras_arquivo.append(caractere.lower())

    if n_caractere > 0 and ultimo != '\n':
        n_linha += 1

    print(n_caractere)
    print(n_linha)
    print(n_palavras)

    for i in range(len(letras)):
        contador = 0

        for j in range(len(letras_arquivo)):
            if letras[i] == letras_arquivo[j]:
                contador += 1

        print(f"{letras[i]}: {contador}")