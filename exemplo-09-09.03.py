import math

def hipotenusa_trianguro(cateto_oposto, cateto_adjacente):
    '''Calcule a medida da hipotenusa de um triangulo com base na medida dos catetos'''
    r = math.sqrt(cateto_oposto**2 + cateto_adjacente**2)
    return r

print("Programa para calcular a hipotenusa de um triangulo")
print()

adjacente = float(input("Informe a medida do cateto adjacente: "))
oposto = float(input("Informe a medida do cateto oposto: "))

hipotenusa = hipotenusa_trianguro(adjacente, oposto)
print()
print(f"A medida da hipotenusa é: {hipotenusa}")