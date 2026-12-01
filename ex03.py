# Apresentação
print("Programa para verificar a pessoa tem autorização para tirar carteira de motorista")
print()
# Entrada de dados
idade = int(input("Informe a sua idade: "))
# Processamento e saidas
if idade >=18 and idade <=70:
    print("Já pode tirar a carteira de motorista")
else:
    print("Não tem idade para tirar a carteira de motorista")