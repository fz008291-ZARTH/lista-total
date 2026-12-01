# Faça um algoritmo que leia o nome e a idade de 7 pessoas. 
# Em seguida, apresente uma lista com os nomes das pessoas que possuem 18 anos ou mais.
print("Programa para apresetar lista de nomes")
print()

pessoas_maiores = []

for i in range(7):
    nome = input(f"Digite o nome da {i + 1}ª pessoa: ")
    idade = int(input(f"Digite a idade de {nome}: "))

    if idade >= 18:
        pessoas_maiores.append(nome)
print()
print("Pessoas com 18 anos ou mais:")
for nome in pessoas_maiores:
    print(nome)