# Apresentação
print("Programa para analisar uma viagem")
print()
# Entrada de dados
distancia = float(input("Informe a distância percorida: "))
duracao = float(input("Informe a duração da viagem: "))
# Processamento e saidas
velocidade_media = distancia/duracao
print()
print(f"Velocidade média {velocidade_media:.2f}km/h")
if velocidade_media>=90:
    print("Motorista está dirigindo muito rápido.")
else:
    print("Motorista está dirigindo dentro do limite de velocidade.")
print()