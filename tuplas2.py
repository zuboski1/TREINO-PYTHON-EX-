lista_de_numeros = ('um', 'dois', 'tres', 'quatro', 'cinco', 'seis', 'sete', 'oito', 'nove', 'dez') 
print(f"{lista_de_numeros}")  
while True:
   
   numero = int(input("Digite um numero entre 1 e 10: ")) 
   if 1 <= numero <=10: 
      print("Voce digitou:", lista_de_numeros[numero - 1]) 
      break 
   else: 
      print("Numero invalido, Tente novamente!")
