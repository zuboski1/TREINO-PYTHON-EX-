largura_da_parede = float(input("largura da parede:" )) 
altura_da_parede = float(input("altura da parede:" ))  
calculo_area = largura_da_parede * altura_da_parede
print('Sua parece tem a dimençao de {}x{} e sua area e de {} metros quadrados. '.format(largura_da_parede, altura_da_parede, calculo_area)) 
tinta = calculo_area / 2  
print('Voce gastara {}L de tinta.'.format(tinta))
