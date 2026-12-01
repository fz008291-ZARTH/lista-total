# Utilizando laço de repetição e sem utilizar listas, 
# faça um algoritmo que solicite 6 números inteiros para o usuário. 
# Apresente, ao final, a soma dos valores.
# a.	Utilizando laço de repetição “for”.
soma = 0
for i in range(6):
    valor = float(input(f"Informe o valor {i+1}: "))
    soma = soma+valor

print(f"Resultado:{soma:.2f}")