#Apresentação
print("Programa para exibir lista de numeros")
print()
#Entrada de dados
numero_1 = int(input("Informe o primeiro numero: "))
numero_2 = int(input("Informe o segundo numero: "))
#Processamento e saídas
for i in range(numero_1, (numero_2+1)):
    print(i,end=",")