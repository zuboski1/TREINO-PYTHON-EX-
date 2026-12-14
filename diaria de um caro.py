quantidade = float(input("Quantos KM foram rodados? :")) 
dia = int(input("Quantod dia foi alugado? :"))  
preco_dia = dia * 60 
preco_km = 0.15 * quantidade  
preco_total = preco_km + preco_dia 
print("O preco do carro ficou em R${:.2f}".format(preco_total))