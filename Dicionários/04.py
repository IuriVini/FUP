def data_antes(d1, d2):
    if d1['ano'] != d2['ano']:
        return d1['ano'] < d2['ano']
    if d1['mes'] != d2['mes']:
        return d1['mes'] < d2['mes']
    return d1['dia'] < d2['dia']

def horario_antes(h1, h2):
    if h1['hora'] != h2['hora']:
        return h1['hora'] < h2['hora']
    if h1['minuto'] != h2['minuto']:
        return h1['minuto'] < h2['minuto']
    return h1['segundo'] < h2['segundo']

def compromisso_antes(c1, c2):
    if data_antes(c1['data'], c2['data']):
        return True
    if data_antes(c2['data'], c1['data']):
        return False
    return horario_antes(c1['horario'], c2['horario'])

n = int(input())
vet = []

for i in range(n):
    dia = input("Dia: ")
    mes = input("Mes: ")
    ano = input("Ano: ")
    hora = input("Hora: ")
    minuto = input("Minuto: ")
    segundo = input("Segundo: ")
    descricao = input("Descricao: ")

    data = {'dia': int(dia), 'mes': int(mes), 'ano': int(ano)}
    horario = {'hora': int(hora), 'minuto': int(minuto), 'segundo': int(segundo)}
    vet.append({'data': data, 'horario': horario, 'descricao': descricao})

for i in range(len(vet) - 1):
    for j in range(len(vet) - 1 - i):
        if compromisso_antes(vet[j + 1], vet[j]):
            vet[j], vet[j + 1] = vet[j + 1], vet[j]

for c in vet:
    print(c)