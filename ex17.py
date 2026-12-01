#Apresentação
print("Programa para multiplicar numeros")
print()
#Entrada de dados
numero_1 = int(input("Informe o primeiro numero: "))
numero_2 = int(input("Informe o segundo numero: "))
#Processamento e saídas
soma = 0
for i in range(numero_1):
    soma = soma + numero_2
print(f"O resultado é {soma}")