# Apresentação
print("Programa para modificar graus Celsius para Fahrenheit")
print()
# Entrada de dados
temp_c = float(input("Informe a temperatura em Celsius: "))
# Processamento
resultado =(9*temp_c + 160)/5
# Saída de dados ( colocado .2f para mostrar somente duas casas decimais
print(f"A temperatura em Fahrenheit é {resultado:.2f}")