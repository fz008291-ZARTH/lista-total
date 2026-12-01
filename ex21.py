#Apresentação
print("Programa para apresentar lista de produtos")
print()
#Entrada de dados
listas = []
for i in range(12):
    lista = input("Informe o produto: ")
    listas.append(lista)
#Processamento
listas.sort()
# Saída de dados
print()
for i in listas:
    print(i)