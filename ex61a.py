# Construa um algoritmo que solicite 15 números inteiros para o usuário. Ao final apresente:
# i.	A quantidade de valores positivos informados
# ii.	A quantidade de valores negativos informados
# iii.	A quantidade de valores “zero” informados
# a.	Utilizando laço de repetição “for”.
positivos = 0
negativos = 0
zeros = 0
for i in range(15):
    numero = int(input(f"Informe o número inteiro {i+1}: "))
    if numero > 0:
        positivos = positivos + 1
    elif numero < 0:
        negativos = negativos + 1
    else:
        zeros = zeros + 1
print("Quantidade de valores positivos:", positivos)
print("Quantidade de valores negativos:", negativos)
print("Quantidade de zeros:", zeros)