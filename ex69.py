# Faça um algoritmo que solicite 4 números (que podem ter casas decimais) e que calcule o 
# inverso destes números. O cálculo do inverso é feito conforme equação abaixo, 
# e este deve ser feito utilizando uma função.
def inverso_numero(numero):
    inverso = 1/numero
    return inverso

n1 = float(input("Informe o primeiro numero: "))
n2 = float(input("Informe o segundo numero: "))
n3 = float(input("Informe o terceiro numero: "))
n4 = float(input("Informe o quarto numero: "))

inverso1 = inverso_numero(n1)
inverso2 = inverso_numero(n2)
inverso3 = inverso_numero(n3)
inverso4 = inverso_numero(n4)

print()
print(f"O inverso do numero: {n1:.2f} é: {inverso1:.2f}")
print(f"O inverso do numero: {n2:.2f} é: {inverso2:.2f}")
print(f"O inverso do numero: {n3:.2f} é: {inverso3:.2f}")
print(f"O inverso do numero: {n4:.2f} é: {inverso4:.2f}")