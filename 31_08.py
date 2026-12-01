import sys
import time
print("Programa para o lançamento da bomba atómica")
print()
senha = input("Informe a senha para lançamento: ")
if senha !="senha secreta":
    print("Senha invalida. Lançamento cancelado.")
    sys.exit(1)
print("Senha correta. Iniciando lançamento.")
print()
print("Contagem regressiva")
print("Precione CTRL + C antes da contagem terminar para abortar o lançamento")
print()
#RANGE COM TRES VALORES PARA APONTAR DE QUANTO EM QUANTO A CONTAGEM VAI PASSANDO
for i in range(10, -1, -1):
    print(f"{i}...")
    time.sleep(1)
print()
print("Lançamento bomba")
print("Boa sorte")

#Aqui ira o comando de lançamento da bomba