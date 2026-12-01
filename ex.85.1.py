QTDE = 7
nomes = [""] * QTDE
idades = [0] * QTDE

for i in range(QTDE):
    nomes[i] = input(f"Informe o nome da pessoa {i + 1}: ")
    idades[i] = int(input(f"Informe a idade da pessoa {i +1}: "))
    print()

print("Pessoas com 18 anos ou mais:")
for i in range(QTDE):
    if idades[i] >= 18:
            print(f"- {nomes[i]}")