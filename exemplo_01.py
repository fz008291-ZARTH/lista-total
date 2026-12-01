#print("Programa para calcular a area de N retangulos")
qtde = int(input("Informe a quantidade de áreas que deseja calcular: "))
i = 0
while i < qtde:
    print()
    lado_a = float(input("Informe a medida do lado A: "))
    lado_b = float(input("Informe a medida do lado B: "))

    area = lado_a*lado_b

    print(f"Área = {area:.2f}")
    print()
    i = i + 1