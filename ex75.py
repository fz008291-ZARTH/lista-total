import funcoes_par

numero_1 = int(input("Informe o primeiro numero inteiro: "))
numero_2 = int(input("Informe o segundo numero inteiro: "))

if funcoes_par.he_par(numero_1) and funcoes_par.he_par(numero_2):
    print("Ambos são pares")
elif funcoes_par.he_par(numero_1) == False and funcoes_par.he_par(numero_2) == False:
    print("Ambos são impares")
else:
    print("Um é par e o outro é impar")