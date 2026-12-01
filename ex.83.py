# Faça um algoritmo que receba 18 números inteiros informados pelo usuário em um vetor. 
# Em seguida, exiba-os em ordem inversa à ordem de entrada.
print("Programa para exibir valores em ordem inversa")
print()
numeros = []

for i in range(18):
    numero = int(input(f"Digite o {i + 1}º número inteiro: "))
    numeros.append(numero)

print()
print("Números em ordem inversa:")
for numero in reversed(numeros):
    print(numero)