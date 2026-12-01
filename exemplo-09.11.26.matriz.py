def cria_matriz(linhas, colunas):
    x = list()

    for i in range(linhas):
        x.append([0] * colunas)

    return x

def exibe_matriz(matriz):
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            print(f"{matriz[i][j]:10.2f}", end="")
        print()

print("Programa para multiplicar uma matriz por uma constante")
print()

QTDE_LINHAS = 3
QTDE_COLUNAS = 4

m = cria_matriz(3, 4)

for i in range(QTDE_LINHAS):
    for j in range(QTDE_COLUNAS):
        m[i][j] = float(input(f"INforme o valor para a linha {i + 1} e coluna {j + 1}: "))

constante = float(input("Informe a contante a utilizar na multiplicação"))

#calculo
resultado = cria_matriz(QTDE_LINHAS, QTDE_COLUNAS)

for i in range(QTDE_LINHAS):
    for j in range(QTDE_COLUNAS):
        resultado[i][j] = m[i][j] * constante
#saidas
print("Matriz resultado: ")
exibe_matriz(resultado)
print()