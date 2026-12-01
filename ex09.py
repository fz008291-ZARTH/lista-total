# Apresentação
print("Programa para mostrar o Índice de Qualidade do Ar")
print()
# Entrada de dados
numero = int(input("Informe o valor:"))
# Processamento e saida
if numero >= 0 and numero <= 50:
    print("BOA")
elif numero >= 51 and numero <= 100:
    print("MODERADA")
elif numero >= 101 and numero <= 150:
    print("RUIM")
elif numero >= 151 and numero <= 200:
    print("MUITO RUIM")
elif numero > 200:
    print("PÉSSIMA")
else:
    print("Índice invalido")