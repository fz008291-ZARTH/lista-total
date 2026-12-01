# Utilizando um laço de repetição e sem utilizar listas, faça um algoritmo que 
# some todos os números inteiros existentes entre 1 e 10000. Obs: O resultado deve dar 50.005.000.
# a.	Utilizando laço de repetição “for”.
print("Programa para mostrar numero inteiros")
soma = 0
for i in range(1,10001):
    soma = soma + i
print(f"Resultado:{soma:.2f}")