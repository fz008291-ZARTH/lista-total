# Crie um algoritmo que solicite que o usuário informe 3 valores e
#  verifique se é possível formar um triângulo com eles. Condição para existência:
#  a soma da medida de 2 lados deve ser maior que a medida do 3o lado
# (ou seja, todas as seguintes condições devem ser verdadeiras):
# Solicita os três valores ao usuário
a = float(input("Digite o primeiro valor: "))
b = float(input("Digite o segundo valor: "))
c = float(input("Digite o terceiro valor: "))

# Verifica a condição de existência do triângulo
if (a + b > c) and (a + c > b) and (b + c > a):
    print("Os valores formam um triângulo!")
else:
    print("Os valores NÃO formam um triângulo.")