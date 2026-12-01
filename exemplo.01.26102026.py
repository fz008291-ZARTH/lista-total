print("Programa para somar 8 valores")
print()

valores = [0]*8

for i in range(len(valores)):
    valores[i] = int(input(f"Informe {i + 1}° valor: "))

soma = 0

for elemento in range(len(valores)):
    soma += valores[elemento]

print(f"Soma dos valors é: {soma}")