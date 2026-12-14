pessoas = {'nome': 'Gustavo', 'sexo': 'M', 'idade': 22} 
del pessoas ['sexo']#deleta   
pessoas['nome'] = 'pedro'# troca o nome 
for a, b in pessoas.items(): 
    print(f'{a} = {b}') 
brasil = [] 
estado1 = {'uf': 'Rio de Janeiro', 'sigla': 'RJ'} 
estado2 = {'uf': 'Rio grande do sul', 'sigla': 'RS'} 
brasil.append(estado1)#adidciona a lsita brasil 
brasil.append(estado2) 
print(brasil[1]) 
print(brasil[1]['sigla'])#vai na numero um e procura o que ta dentro de sigla 
