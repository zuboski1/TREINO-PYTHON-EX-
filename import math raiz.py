import math #importa formas matematicas   
import random # gera numeros aleatios 
nume = random.randint(1, 50)# randit sao numeros inteiros se for so random sao numeros reais/flutuante 
print(nume)
num = int(input('Digite um numero: ')) 
raiz = math.sqrt(num) 
print('A raiz de {} e igual a {:.2f}'.format(num, math.floor(raiz))) 


