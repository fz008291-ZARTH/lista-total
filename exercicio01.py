# Apresentação
print("Programa para calcular a area de um triângulo")
print()
# Entrada de dados
altura_a = float(input("Informe a medida da altura h: "))
base_b = float(input("Informe a medida da base b: "))
# Processamento
resultado = altura_a * base_b/2
# Saída de dados ( colocado .2f para mostrar somente duas casas decimais
print(f"A área do triângulo é {resultado:.2f}²")