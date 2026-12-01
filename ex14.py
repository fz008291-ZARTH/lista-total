#Apresentação
print("Programa para calcular a área de N circulos")
print()
#Entrada de dados
qtde = int(input("De quantos circulos deseja calcular a área?"))
#Processamento e saídas
for i in range(qtde):
    print()
    raio = float(input("Informe o raio do circulo: "))
    area = 3.141592*raio**2
    print(f"a área é {area:.6f}")
    print("========================")