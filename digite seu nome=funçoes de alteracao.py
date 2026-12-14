nome = str(input("Digite seu nome completo: ")).strip() #o ponto strip remove espaços antes e depois.
nome_d = nome.split()  
print("Analisando seu nome...") 
print("Seu nome em maisuculo e {}".format(nome.upper())) 
print("Seu nome em minusculo e {}".format(nome.lower())) 
print("Seu nome ao todo tem {} letras".format(len(nome.replace(" ", ""))))# replace transforma os espaços dixando sem e o len conta (como se fizesse uma frasse nova e dps contasse ela com o len como uma frase inteira) 
print("Seu nome ao todo tem {} letras".format(len(nome) - nome.count(' '))) # conta as letras com len dps procura quantos espacos tem como o count e diminui.  
print("Seu primeiro nome e {} e ele tem {} letras".format(nome_d[0], len(nome_d[0]))) 
