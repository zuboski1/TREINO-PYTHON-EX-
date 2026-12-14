from random import randint
computador = randint(0, 5)#faz o computador sortear  
print('-=-' * 20)#so pra desenhar os risquinhos 
print('Vou pensar em um numero entre 0 e 5. tente adivinhar....') 
print('-=-' * 20) 
jogador = int(input('Em que numero eu pensei? '))#jogador tenta adivinhar 
if jogador == computador:
    print('Voce acertou o numero e : {}'.format(computador)) 
else: 
    print('Voce errou o numero era : {}'.format(computador))