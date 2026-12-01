# Construa um algoritmo que solicite 2 números inteiros. Na sequência, calcule o “dobro - 1” 
# desses valores. Faça o cálculo em uma função.
def dobro_menos_1(numero):
    return numero * 2 - 1

n1 = int(input("Informe o primeiro numero: "))
n2 = int(input("Informe o segundo numero: "))

d1 = dobro_menos_1(n1)
d2 = dobro_menos_1(n2)

print()
print(f"Primeiro resultado: {d1}")
print(f"Segundo resultado: {d2}")