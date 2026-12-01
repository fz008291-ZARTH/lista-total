# Apresentação
print("Programa para calcular média final de um aluno")
print()
# Entrada de dados
nota_1 = float(input("Informe o valor na nota 1: "))
nota_2 = float(input("Informe o valor da nota 2: "))
nota_3 = float(input("Informe o valor da nota 3: "))
# Processamento
resultado_1 =nota_1+nota_2+nota_3
resultado_2 =resultado_1/3
# Saída de dados ( colocado .2f para mostrar somente duas casas decimais
print(f"A média final é: {resultado_2:.2f}")