#Apresentação
print("Programa para converter a altura")
print()
#Entrada de dados
#Processamento e saídas
for i in range(3):
    altura_metros = float(input(f"Informe a altura da pessoa {i+1}: "))
    altura_pes = altura_metros*3.28084
    print(f"Resultado:{altura_pes:.2f}")
