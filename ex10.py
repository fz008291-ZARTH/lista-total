# Apresentação
print("Programa para analisar a velocidade de um veiculo")
print()
# Entrada de dados
velocidade = float(input("Informe a velocidade: "))
# Processamento e saidas
if velocidade <=100:
    print("Boa viagem")
else:
    exesso = velocidade-100 
    print(f"Multado por excesso de velocidade. Você ultrapassou o limite de velocidade em:{exesso:.2f}km/h")