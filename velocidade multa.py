velocidade = float(input('Qual a velocidade do carro? ')) 
if velocidade > 80: 
    print('MULTADO! Voce exedeu o limite permitido que e 80Km/h') 
    multa = (velocidade - 80) * 7 
    print('Voce deve pagar uma multa de R${:.2f}!'.format(multa)) 
print('Tenha um bom dia! Dirija com segurança!')