# Apresentação
print("Programa para analisar a temperatura")
print()
# Entrada de dados
temp = float(input("Informe a temperatura: "))
# Processamento e saidas
if temp >=25:
    print("Está quente. Vista roupas leves.")
elif temp <=17:
    print("Está frio. Leve casaco.")
else:
    print("Está agradável. Vista-se confortavelmente.")