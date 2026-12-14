salario = float(input('Digite o salario atual: ')) 
if salario <= 1250: 
    print('O seu aumento foi 15% R$:{:.2f}'.format(salario + (salario * 15 / 100)  ))  
else: 
    print('O seu aumento foi de 10% R$:{:.2f}'.format(salario + (salario * 10 / 100)))
    