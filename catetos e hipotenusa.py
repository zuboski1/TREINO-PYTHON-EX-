import math
num1 = float(input("Digite o cateto oposto: ")) 
num2 = float(input("Digite o cateto adjacente: "))  
num3 = (num1 ** 2 + num2 ** 2) ** (1/2)
print('A hipotenusa vai medir {:.2f}'.format(num3))# maneira 1 usando calculo 
print('A hipotenusa vai medir {:.2f}'.format(math.hypot(num1, num2)))# maneira 2 usando biblioteca math