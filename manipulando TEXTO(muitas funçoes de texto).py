frase = str('curso em video python')#cada letra tem um numero essa começa em 0 e termina no 20.  
print(frase[9:21])#comeca no 9 e termina no 20.
print(frase[:5])# :5 começa do inicio ate a letra 4. 
print(frase[9:21:2])#ele vai de 9 ate a 20 so que pula duas letra por causa do :2. 
print(frase[5:])#começa do 5 3 vai ate o final. 
print(frase[9::3])#vai de 9 ate o final e coloca de 3 em 3. 
print(frase.count('o'))#quanta quantos 'o' na frase como e so o minusculo e so minusculo.  
print(len(frase))# len vem de comprimento entao ela conta os micro espaços que e 21.
print(frase.count('o',0,13))# ele busca quantos 'o' tem entre 0 e 13, como ele exlui o ultimo numero(13) ele le do 0 ao 12. 
print(frase.find('deo'))#mostra onde ele começa a palavra 'deo'. 
print(frase.find('Android'))#retorna -1, isso significa que ele nao encontrou. 
print('curso' in frase)#Escreve True que significa que SIM tem esta palavra. 
print(frase.replace('python','android'))#substitui a palavra, nao e na str e uma forma secundaria
print(frase.upper())#transforma tudo pra maiusculo. 
print(frase.lower())#transforma tudo em minusculo. 
print(frase.capitalize())#transforma tudo em minusculo e a primeira maiscula. 
print(frase.title())#quando tem uma quebra de palavra ele deixa em maisculo a primeira letra.  
print(frase.strip())#remove os espaços da frase caso tenham espaços errados. 
print(frase.rstrip())#remove os espaços do final da frase caso tenham espaços errados(R de Right).
print(frase.lstrip())#remove os espaços no começo da frase caso tenham espaços errados(L de left). 
print(frase.split())#divide cada palavra em um formando 3 elementos separando os espaços. 
frase_a = 'curso em video python' 
dividido = frase_a.split()#transforma a frase em blocos 'cursos' 'em' 'video' 'python',0,1,2,3.
print(dividido[2][3])#pega o bloco '2' e a '3' letra do bloco.