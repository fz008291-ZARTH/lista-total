# Apresentação
print("Programa para analisar um valor")
print()
# Entrada de dados
valor1 = float(input("Informe o primeiro valor: "))
valor2 = float(input("Informe o segundo valor: "))
# Processamento e saidas
soma = valor1+valor2
print (f"{soma:.2f}")
if soma > 100:
    print("Valor muito alto")
else:
    print("Valor muito baixo")