import csv

moedas = []

# Carrega os dados do arquivo
with open("moedas.csv", "r", encoding="utf-8", newline="") as arquivo:
    leitor = csv.DictReader(arquivo)

    for linha in leitor:
        moedas.append({
            "nome": linha["nome"],
            "cotacao": float(linha["cotacao"])
        })

# Solicita o valor e a moeda de destino
valor_reais = float(input("Digite o valor em R$: ").replace(",", "."))
moeda_destino = input("Digite o nome da moeda de destino: ").strip()

# Procura a moeda e calcula a conversão
moeda_encontrada = None

for moeda in moedas:
    if moeda["nome"].lower() == moeda_destino.lower():
        moeda_encontrada = moeda
        break

if moeda_encontrada:
    valor_convertido = valor_reais / moeda_encontrada["cotacao"]
    print(
        f"Valor convertido para {moeda_encontrada['nome']}: "
        f"{valor_convertido:.2f}"
    )
else:
    print("Moeda não encontrada no arquivo.")