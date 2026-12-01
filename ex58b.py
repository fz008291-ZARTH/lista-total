# Utilizando laço de repetição e sem utilizar listas, 
# faça um algoritmo que solicite 6 números inteiros para o usuário. 
# Apresente, ao final, a soma dos valores.
# b. Utilizando laço de repetição “while”.
i = 0
soma = 0
while i <= 5:
    valor = float(input(f"Informe o valor {i+1}: "))
    soma = soma+valor
    i = i + 1
print(f"Resultado:{soma:.2f}")