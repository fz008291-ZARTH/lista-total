# Apresentação
print("Programa para calcular IMC")
print()
# Entrada de dados
genero = (input("Digite 1 se você é homem e 2 se você é mulher: "))
h = float(input("Informe a sua altura: "))
# Processamento e saida
if genero == 1:
    imc_h = 72.7*h-58
    print(f"O seu IMC é:{imc_h:.2f}")
else:
    imc_m = 62.1*h-44.7
    print(f"O seu IMC é:{imc_m:.2f}")