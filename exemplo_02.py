#print("Programa para calcular a area de N retangulos")
qtde = int(input("Informe a quantidade de áreas que deseja calcular: "))

continua = "S"
while continua == "S":
    print()
    lado_a = float(input("Informe a medida do lado A: "))
    lado_b = float(input("Informe a medida do lado B: "))

    area = lado_a*lado_b

    print(f"Área = {area:.2f}")
    print()
    continua = input("Deseja executar novamente? S para sim; outro caractere para não: ")