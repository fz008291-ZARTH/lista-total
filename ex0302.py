#Apresentação
print("Programa para calcular a área de N retângulos")
print()

#Entrada de dados
qtde = int(input("Dequantos retangulos deseja calcular a área?"))

#Processamento e saídas
for i in range(qtde):
    print()
    lado_a = float(input("Informe a medida do lado a:"))
    lado_b = float(input("Informe a medida do lado b:"))
    
    area = lado_a*lado_b
    
    print(f"a área é {area:.2f}")
    print("========================")