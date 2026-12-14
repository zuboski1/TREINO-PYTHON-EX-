for c in range(0, 6): 
    print('oi') 
    print('FIM') 
for b in range(1, 7):#ele ignora o ultimo numero por isso vai contar de 1 a 6 
    print(b) 
for a in range(6, 0, -1):# vai sempre tirando um ate chegar em 1 
    print(a)   
n = int(input('Digite um numero: ')) 
for t in range(0, n+1):#ele acresenta um numero e faz a contagem.
    print(t)  
nume = int(input('Digite um numero:')) 
soma = 0 
for e in range(0, nume): 
    num = int(input('Digite um valor: '))  
    soma += num
print('fim') 
print('A soma dos numeros e : {}'.format(soma)) 
from time import sleep#faz a funçao de esperar 
for l in range(1, 11):
    print(l)
    sleep(1)  # espera 1 segundo