print("Programa para exibir pessoas altas")
print()

dados = list()

# Solicita os dados
for i in range(5):
    nome = input("Informe o nome da pessoas {i + 1}: ")
    sexo = input(f"Informe o sexo da pessoa {1 + 1}(M\N): ")
    altura = float(input(f"Informe a altura da pessoa {i + 1}"))
    dado_pessoa = (nome, sexo, altura)
    dados.append(dado_pessoa)

#Exibe os resultados
print()
print("Pessoas selecionadas")

for registro in dados:
    if (registro[1] =="M" and registro[2] >= 1,75 or registro[1] ==  "F" and registro[2] >= 1,65):
        print(f" -{registro[0]}")