quanto = float(input("qual o valor do funcionario R$:"))
desconto = int(input("qual o valor do aumento: ")) 
novo_preço = quanto + (quanto * desconto / 100)  
print("Se salario com aumento e R${:.2f}".format(novo_preço))