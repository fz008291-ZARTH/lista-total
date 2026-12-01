#Faça um algoritmo que solicite 10 números inteiros para o usuário e armazene-os em um vetor. 
# Solicite também um outro número inteiro X. Como resultado, conte quantas vezes o 
# número X aparece dentro do vetor com os números informados inicialmente.
numeros = []

for i in range(10):
    numero = int(input(f"Digite o {i + 1}º número inteiro: "))
    numeros.append(numero)

x = int(input("Digite outro número inteiro (X): "))

quantidade = numeros.count(x)

print(f"O número {x} aparece {quantidade} vez(es) no vetor.")
