#Apresentação
print("Programa para ordenar uma lista de nomes e dar as boas vindas")
print()
#Entrada de dados
nomes = []
for i in range(5):
    nome = input("Informe um nome: ")
    nomes.append(nome)
#Processamento
nomes.sort()
# Saída de dados
print()
for i in nomes:
    print(f"Olá {i}! Seja bem vindo(a)")