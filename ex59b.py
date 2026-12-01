# Utilizando um laço de repetição e sem utilizar listas, faça um algoritmo que 
# some todos os números inteiros existentes entre 1 e 10000. Obs: O resultado deve dar 50.005.000.
# b.	Utilizando laço de repetição “while”.
print("Programa para mostrar numero inteiros")
i = 0
soma = 0
while i <= 10000:
    soma = soma + i
    i = i + 1
print(f"Resultado:{soma:.2f}")