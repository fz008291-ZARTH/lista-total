#Apresentação
print("Programa para exibir lista de numeros")
print()
#Entrada de dados
numero_1 = int(input("Informe o primeiro numero: "))
numero_2 = int(input("Informe o segundo numero: "))
#Processamento e saídas
soma = 0
for i in range(numero_1, (numero_2+1)):
    soma += i
print(f"A soma dos numeros entre {numero_1} e {numero_2} é: {soma}")