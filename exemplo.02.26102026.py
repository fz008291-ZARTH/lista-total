print("Programa para classificar 10 valores")
print()

valores = [0] * 10

for i in range(len(valores)):
    valores[i] = float(input(f"Informe o {i + 1}° valor: "))
#calculo da média
soma = 0
for i in range(len(valores)):
    soma += valores[i]

media = soma / len(valores)

print()
print(f"Media dos valores = {media}")
print()
print("Valores menores que a média: ")
for i in range(len(valores)):
    if valores[i] < media:
        print(valores[i])

print()
print("Valores maiores ou iguais a média: ")
for i in range(len(valores)):
    if valores[i] >= media:
        print(valores[i])

