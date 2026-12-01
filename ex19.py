#Apresentação
print("Programa para mostrar numeros")
print()
#Entrada de dados
numeros = []
# solicitar varios valores e armazenar
for i in range(10):
    numero = float(input("Informe um numero: "))
    numeros.append(numero)
#Processamento
menor_valor = min(numeros)
maior_valor = max(numeros)
# Saída de dados
print()
print(f"O menor numero é {menor_valor:.2f}")
print(f"O maior numero é {maior_valor:.2f}")
print(f"A soma dos números é {sum(numeros):.2f}")