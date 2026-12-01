def busca_dados_arquivo():
    dados = {}

    arquivo = open("paises-capitais.csv", mode="r", encoding="utf8")
    try:
        for linha in arquivo:
            partes = linha.split(";")
            if len(partes) == 3:
                pais = partes[0]
                sigla = partes[1]
                capital = partes[2]
                dados[sigla] = (pais, capital)
    finally:
        arquivo.close()

    return dados

print("Programa para identificar o país e a capital")

dados = busca_dados_arquivo()
sigla = input("Informe a sigla do pais desejado: ").upper()

print()
if sigla in dados:
    print(f" Nome do pais: {dados[sigla][0]}")
    print(f" Capital: {dados[sigla][1]}")
else:
    print("Sigla não encontrado")menores_de_18 = []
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