# Faça um algoritmo que permita calcular a área de vários círculos. 
# Após cada execução, pergunte ao usuário se ele quer executar o cálculo novamente. 
# A cada execução, faça o cálculo a seguir: Fórmula: Pi * Raio²
import math

continua = "S"
while continua == "S":
    print("Programa para calcular a área de círculos")
    raio = float(input("Informe o raio: "))

    area = math.pi * raio**2

    print(f"Área = {area:.2f}")
    print()
    continua = input("Deseja executar novamente? S para sim; outro caractere para não: ")
    print()