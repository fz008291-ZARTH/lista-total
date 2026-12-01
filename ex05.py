# Apresentação
print("Programa para calcular o resultado de um aluno")
print()
# Entrada de dados
nota_1 = float(input("Informe a nota 1: "))
nota_2 = float(input("Informe a nota 2: "))
nota_3 = float(input("Informe a nota 3: "))
# Processamento e saidas
media = (nota_1+nota_2+nota_3)/3
print()
print(f"Média das notas:{media:.2f}")
if media >=7:
    print("Aprovado")
else:
    if media >= 4:
        print("Em recuperação")
    else:
        print("Reprovado")