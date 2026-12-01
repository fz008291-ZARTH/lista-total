# Escreva um algoritmo que solicite dois números e uma operação. 
# Em seguida, efetue a operação sobre os dois termos informados pelo usuário. 
# O algoritmo deve suportar as seguintes operações:
n_01 = float(input("Informe o primeiro numero: "))
n_02 = float(input("Informe o segundo numero: "))
op = str(input("Informe a operação desejada, a = soma, b = subtração, c = multiplicação, d = divisão, e = potencia, f = raiz."))
if op == "a":
    print(f"O resultado da soma é: {n_01+n_02:.2f}")
elif op == "b":
    print(f"O resultado da subtração é: {n_01-n_02:.2f}")
elif op == "c":
    print(f"O resultado da multiplicação é: {n_01*n_02:.2f}")
elif op == "d":
    print(f"O resultado da divisão é: {n_01/n_02:.2f}")
elif op == "e":
    print(f"O resultado do calculo de potencia é: {n_01**n_02:.2f}")
elif op == "f":
    print(f"O resultado do calculo de raiz é: {n_01**(1/n_02):.2f}")