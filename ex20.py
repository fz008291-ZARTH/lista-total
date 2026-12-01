#Apresentação
print("Programa para apresentar altura das pessoas")
print()
#Entrada de dados
alturas = []
for i in range(15):
    altura = float(input("Informe a altura: "))
    alturas.append(altura)
#Processamento
menor_altura = min(alturas)
maior_altura = max(alturas)
media = sum(alturas)/len(alturas)
# Saída de dados
print()
print(f"A menor pessoa tem {menor_altura:.2f}")
print(f"O maior pessoa tem {maior_altura:.2f}")
print(f"A média da altura das pessoas é {media:.2f}")