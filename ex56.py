#Utilizando o laço “while”, faça um algoritmo para mostrar a tabuada.
#O usuário deverá informar de qual número ele deseja ver a tabuada.
tabuada = int(input("Informe o numero que deseja calcular a tabuada: "))
i = 0
while i < 11:
    resultado = tabuada * i
    print(f"{tabuada} x {i} = {resultado}")
    i = i + 1