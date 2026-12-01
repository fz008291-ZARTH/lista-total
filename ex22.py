# Apresentação
print("Programa para apresentar idades")
print()
# Entrada de dados
idades = []
for i in range(11):
    idade = int(input("Informe a sua idade: "))
    idades.append(idade)
menor_idade = min(idades)
maior_idade = max(idades)
media_idade = sum(idades)/len(idades)
print(f"A menor idade é {menor_idade:.0f}")
print(f"A maior idade é {maior_idade:.0f}")
print(f"A idade média é {media_idade:.0f}")
print(f"A quantidade de idades informadas é {len(idades):.0f}")