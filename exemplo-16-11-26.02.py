print("Programa para solicitar 16 valores únicos")
print()

QTDE_VALORES = 16

valores = list()

while (len(valores) < QTDE_VALORES):
    v = int(input("Informe um valor ainda não informado: "))

    if v not in valores:
        valores.append(v)
    else:
        print("Este valor já foi informado anteriormente. Informe outro.")
        print()

valores.sort()

for valor in valores:
    print(f"* {valor}")