quanto = float(input("Quanto custa seu produto? R$:"))
desconto = int(input("Digite o valor do desconto: ")) 
novo_preço = quanto - (quanto * desconto / 100)  
print("O preco com deconto e R$:{}".format(novo_preço))
