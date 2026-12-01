#Construa um algoritmo para calcular a raiz de índice “n” de um 
#número x qualquer. O algoritmo deve solicitar o valor de “x” e o valor de “n” e, 
#em seguida, calcular a raiz utilizando a seguinte propriedade:
print("Programa para calcular a raiz")
print()
#Entrada de Dados
num = float(input("Informe um numero:  "))
ind = float(input("Informe o numero de indice: "))
#Processamento
raiz = num**(1/ind)
#Saidas
print(f"A raiz do numero é: {raiz:.2f}")