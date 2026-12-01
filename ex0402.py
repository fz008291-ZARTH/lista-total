#Apresentação
print("Programa para mostrar notas")
print()
#Entrada de dados
notas = []
# solicitar varios valores e armazenar
for i in range(7):
    nota = float(input("Informe uma nota: "))
    notas.append(nota)
#Processamento
menor_valor = min(notas)
maior_valor = max(notas)
# Saída de dados
print()
print(f"O menor valor é {menor_valor:.2f}")
print(f"O maior valor é {maior_valor:.2f}")