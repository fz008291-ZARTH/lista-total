print("Programa para classificar o sexo das pessoas")
print()

nomes = [""] * 5
sexos = [""] * len(nomes)

for i in range(len(nomes)):
    nomes[i] = input(f"INforme o nome da pessoa {i + 1}: ")
    sexos[i] = input(f"Informe o sexo da pessoa {i + 1}: (M ou F): ")

print()
print("Pessoas do sexo masculino:")
for i in range(len(nomes)):
    if sexos[i].upper() == "M":
        print(f"- {nomes[i]}")

print()
print("Pessoas do sexo feminio:")
for i in range(len(nomes)):
    if sexos[i].upper() == "F":
        print(f"- {nomes[i]}")
