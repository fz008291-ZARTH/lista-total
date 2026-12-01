# Faça um algoritmo que solicite 12 números inteiros para o usuário. 
# Em seguida, apresente na tela os números pares e, em seguida, os números ímpares.
print("Programa para apresentar números pares e ímpares")
print()

numeros = []

for i in range(12):
    numero = int(input(f"Digite o {i + 1}º número inteiro: "))
    numeros.append(numero)

print("\nNúmeros pares:")
for numero in numeros:
    if numero % 2 == 0:
        print(numero)

print("\nNúmeros ímpares:")
for numero in numeros:
    if numero % 2 != 0:
        print(numero)