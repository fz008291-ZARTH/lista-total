# Construa um algoritmo que solicite para o usuário o nome e idade de 10 pessoas,
# armazenando o nome e a idade de cada pessoa em uma tupla. 
# Depois, apresente as pessoas em 2 grupos distintos: 
# primeiro as pessoas com menos de 18 anos e, depois, as pessoas com 18 anos ou mais.
menores_de_18 = []
maiores_ou_iguais_a_18 = []

for i in range(10):
    nome = input(f"Digite o nome da {i + 1}ª pessoa: ")
    idade = int(input(f"Digite a idade de {nome}: "))

    pessoa = (nome, idade)

    if idade < 18:
        menores_de_18.append(pessoa)
    else:
        maiores_ou_iguais_a_18.append(pessoa)

print("\nPessoas com menos de 18 anos:")
for nome, idade in menores_de_18:
    print(f"{nome} — {idade} anos")

print("\nPessoas com 18 anos ou mais:")
for nome, idade in maiores_ou_iguais_a_18:
    print(f"{nome} — {idade} anos")
