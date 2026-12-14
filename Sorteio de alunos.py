import random
primeiro = str(input('Primeiro aluno: '))
segundo = str(input('segundo aluno: ')) 
terceiro = str(input('Terceiro aluno: ')) 
quarto = str(input('Quarto aluno: ')) 
lista = [primeiro, segundo, terceiro, quarto] 
escolhido = random.choice(lista)#choice significa escolha em ingles, ele escolhe algum da lista acima  
print('O aluno escolhido foi {}'.format(escolhido))