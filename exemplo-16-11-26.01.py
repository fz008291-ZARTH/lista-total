print("Programa para identificar pessoas altas")
print()

dados = []

for i in range(5):
    dado_pessoa = {}
    dado_pessoa["nome"] = input(f"Informe o nome da {i + 1} pessoa: ")
    dado_pessoa["sexo"] = input(f"Informe o sexo da {i + 1} pessoa (M/F): ")
    dado_pessoa["altura"] = float(input(f"Informe a altura da {i + 1} pessoa: "))
    dados.append(dado_pessoa)

print()
print("Pessoas selecionadas")
for pessoa in dados:
    if (pessoa["sexo"] == "M" and pessoa["altura"] >= 1.75) \
      or (pessoa["sexo"] == "F" and pessoa["altura"] >= 1.65):
        print(f"* {pessoa["nome"]}")