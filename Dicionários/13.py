
usuario = {}
usuario['nome'] = input()
usuario['endereco'] = input()
usuario['nascimento'] = input()
usuario['cidade'] = input()
usuario['cep'] = input()
usuario['email'] = input()

data_valida = True

if len(usuario['nascimento']) != 10:
    data_valida = False

if data_valida:
    if usuario['nascimento'][2] != '/':
        data_valida = False
    if usuario['nascimento'][5] != '/':
        data_valida = False

if data_valida:
    if not usuario['nascimento'][0:2].isdigit():
        data_valida = False
    if not usuario['nascimento'][3:5].isdigit():
        data_valida = False
    if not usuario['nascimento'][6:10].isdigit():
        data_valida = False

if data_valida:
    dia = int(usuario['nascimento'][0:2])
    mes = int(usuario['nascimento'][3:5])
    ano = int(usuario['nascimento'][6:10])

    if dia < 1 or dia > 31:
        data_valida = False

    if mes < 1 or mes > 12:
        data_valida = False

    if ano < 1:
        data_valida = False

    if mes == 4 or mes == 6 or mes == 9 or mes == 11:
        if dia > 30:
            data_valida = False

    if mes == 2:
        if ano % 400 == 0 or (ano % 4 == 0 and ano % 100 != 0):
            if dia > 29:
                data_valida = False
        else:
            if dia > 28:
                data_valida = False

if data_valida == False:
    print("Data errada")


cep_valido = True

if len(usuario['cep']) != 10:
    cep_valido = False

if cep_valido:
    if usuario['cep'][2] != '.' or usuario['cep'][6] != '-':
        cep_valido = False

    if not usuario['cep'][0:2].isdigit():
        cep_valido = False
    if not usuario['cep'][3:6].isdigit():
        cep_valido = False
    if not usuario['cep'][7:10].isdigit():
        cep_valido = False

if cep_valido == False:
    print("CEP errado")


email_valido = True

if '@' not in usuario['email'] or '@' == usuario['email'][0]:
    email_valido = False

if '.' not in usuario['email']:
    email_valido = False

if 'hotmail' not in usuario['email'] and 'yahoo' not in usuario['email']:
    email_valido = False

if email_valido:
    if '@' in usuario['email']:
        posicao = usuario['email'].index('@')

        if '.' not in usuario['email'][posicao:]:
            email_valido = False

if email_valido == False:
    print("E-mail errado")


if data_valida and email_valido and cep_valido:
    print(usuario)
