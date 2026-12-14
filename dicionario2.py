estado = dict() 
brasil = list() 
for c in range(0, 5): 
    estado['uf'] = str(input('Unidade federativa: ')) 
    estado['sigla'] = str(input('Sigla do estado: ')) 
    if estado['uf'].lower() == 'pare': 
        break 
    if estado['sigla'].lower() == 'pare': 
        break
    brasil.append(estado.copy())#copia do estado 
for e in brasil: 
    for v in e.values():#pega apenas os valores do dicionario 
        print(v)