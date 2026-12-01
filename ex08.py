# Apresentação
print("Programa para mostrar um numero")
print()
# Entrada de dados
numero = int(input("Informe um numero inteiro:"))
# Processamento e saida
if numero < 0:
    negativo = numero*2+1
    print(negativo)
elif numero > 0:
    positivo = numero*3-1
    print(positivo)
elif numero == 0:
    print(0)