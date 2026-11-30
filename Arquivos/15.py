arquivo = input()
dia_hoje = int(input())
mes_hoje = int(input())
ano_hoje = int(input())
arquivo_out = arquivo + '.out'

with open(arquivo, 'r') as entrada, open(arquivo_out, 'w') as output:
    while True:
        linha = entrada.readline()
        if linha == '':
            break
        linha = linha.rstrip("\r\n")
        if linha.strip() == '':
            continue

        nome, data = linha.split('\t')
        dia, mes, ano = map(int, data.split())

        idade = ano_hoje - ano
        if (mes_hoje, dia_hoje) < (mes, dia):
            idade -= 1
        if idade < 18:
          idade_valor = 'menor de idade'
        elif idade > 18:
          idade_valor = 'maior de idade'
        else:
          idade_valor = 'entrando na maioridade'
        output.write(f"{nome}\t{idade}\t{idade_valor}\n")

with open(arquivo_out, 'r') as saida:
    print(saida.read(), end='')
    