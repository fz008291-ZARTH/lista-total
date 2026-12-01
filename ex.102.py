# Refaça a questão 99, mas agora armazenando os dados de cada uma das
# pessoas em um dicionário ao invés de uma tupla.

menores_de_18 = []
maiores_ou_iguais_a_18 = []

for i in range(10):
    nome = input(f"Digite o nome da {i + 1}ª pessoa: ")
    idade = int(input(f"Digite a idade de {nome}: "))

    pessoa = {"nome": nome, "idade": idade}

    if idade < 18:
        menores_de_18.append(pessoa)
    else:
        maiores_ou_iguais_a_18.append(pessoa)

print("\nPessoas com menos de 18 anos:")
for pessoa in menores_de_18:
    print(f"{pessoa['nome']} — {pessoa['idade']} anos")

print("\nPessoas com 18 anos ou mais:")
for pessoa in maiores_ou_iguais_a_18:
    print(f"{pessoa['nome']} — {pessoa['idade']} anos")