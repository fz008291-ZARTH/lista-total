#Apresentação
print("Programa para mostrar a tabuada")
print()
#Entrada de dados
tabuada = int(input("Informe de que número deseja ver a tabuada "))
#Processamento e saídas
for i in range(0,11):
    resultado = tabuada*i
    print(f"{tabuada} x {i} = {resultado}")