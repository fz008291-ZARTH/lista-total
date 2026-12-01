# Faça um algoritmo que solicite 8 valores inteiros e salve-os em um vetor X. 
# Em seguida, solicite mais 8 valores inteiros e salve-os em um outro vetor Y. 
# Apresente na tela, como resultado, 
# cada um dos valores de X multiplicados pelo valor existente na mesma posição em Y.
X = []
Y = []

for i in range(8):
    valor = int(input(f"Digite o {i + 1}º valor para o vetor X: "))
    X.append(valor)

for i in range(8):
    valor = int(input(f"Digite o {i + 1}º valor para o vetor Y: "))
    Y.append(valor)

print("Resultados das multiplicações:")
for i in range(8):
    resultado = X[i] * Y[i]
    print(f"X[{i}] * Y[{i}] = {X[i]} * {Y[i]} = {resultado}")
