# Apresentação
print("Programa para calcular os juros")
print()
# Entrada de dados
capital_c = float(input("Informe o valor de capital: "))
juros_j = float(input("Informe a taxa de juros: "))
tempo_n = float(input("Informe o tempo do regime: "))
# Processamento
resultado =(capital_c*(juros_j/100)*tempo_n)
# Saída de dados ( colocado .2f para mostrar somente duas casas decimais
print(f"A taxa de juros é: {resultado:.2f}%")