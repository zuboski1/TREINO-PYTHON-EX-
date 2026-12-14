numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] 
 
pares = []  
impares = [] 
for num in numeros:# percorer a lista acima e colocar cda um na sua propria lista se e par ou impar. 
    if num % 2 == 0: 
        pares.append(num) 
    else: 
        impares.append(num) 
print("Todos os numeros: ", numeros) 
print("Apenas pares: ", pares)  
print("Apenas impares: ", impares)
   
