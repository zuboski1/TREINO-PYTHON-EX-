numero = int(input("Digite um numero inteiro: ")) 
print('Escolha uma das bases para conversao: ') 
print("[ 1 ] converter para numero BINARIO") 
print("[ 2 ] converter para numero OCTAL")  
print("[ 3 ] converter para numero HEXADECIMAL")   
opcao = int(input("Digite sua opçao:")) 
if opcao == 1: 
    print('{} covertido para BINARIO e igual a {}'.format(numero, bin(numero)[2:])) 
elif opcao == 2: 
    print('{} convertido para OCTAL e igual a {}'.format(numero, oct(numero)[2:])) 
elif opcao == 3: 
    print('{} convertido para HEXADECIMAL e igual a {}'.format(numero, hex(numero)[2:])) 
else: 
    print('Opçao invalida, Tente novamente.')