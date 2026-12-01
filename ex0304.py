#Apresentação
print("Programa para somar 10 valores")
print()
#Entrada de dados
#Processamento e saídas
soma = 0
for i in range(10):
    valor = float(input(f"Informe o valor {i+1}: "))
    soma = soma+valor

print(f"Resultado:{soma:.2f}")