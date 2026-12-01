# Faça um algoritmo que solicite 11 valores para o usuário e salve-os em um vetor. 
# Depois de solicitar todos os valores, apresente-os na tela. 
# Entre cada linha apresentada, inclua um separador (por exemplo, "-----------")
valores = []

for i in range(11):
    valor = input(f"Digite o {i + 1}º valor: ")
    valores.append(valor)

print("\nValores informados:")
for i, valor in enumerate(valores):
    print(valor)
    if i < 10:
        print("----------------")