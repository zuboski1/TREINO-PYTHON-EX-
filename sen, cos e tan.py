import math
angulo = float(input('Digite o angulo que voce deseja: ')) 
seno = math.sin(math.radians(angulo))# o radian deixa em radianos/ converte em numeros 
print('O angulo de {} tem o SENO de {:.2f}'.format(angulo, seno))  
cos = math.cos(math.radians(angulo)) 
print('O angulo de {} tem o COSSENO de {:.2f}'.format(angulo, cos))
tangente = math.tan(math.radians(angulo)) 
print('O angulo de {} tem a TANGENTE de {:.2f}'.format(angulo, tangente))