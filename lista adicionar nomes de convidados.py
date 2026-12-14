convidados = [] 
 
quantidade = int(input("Quantos convidados voce quer adicionar?")) 
 
for i in range(quantidade):# i comeca sempre em 0
    nome = input(f"Digite o nome do convidado {i+1}: ") # ja que o i começa no 0 e 0+1 
    convidados.append(nome) 

print("\n --- Sua lista de convidados ---")  
print("Seu numero de convidados e:",len(convidados)) 

