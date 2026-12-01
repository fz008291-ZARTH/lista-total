#Apresentação
print("Programa para apresentar a média de temperaturas")
print()
#Entrada de dados
temperaturas = []
for i in range(10):
    temperatura = float(input("Informe a temperatura: "))
    temperaturas.append(temperatura)
#Processamento
media = sum(temperaturas)/len(temperaturas)
# Saída de dados
print()
print(f"A média das temperaturas informadas é {media:.2f}")