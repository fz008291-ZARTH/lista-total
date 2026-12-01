import funcoes_temperatura


def converte_celsius_para_fahrenheit():
    print("programa para converter temperatura de Celsuis para Fahrenheis")
    print()

    celsius = float(input('informe a temperatura em C:'))
    resultado = funcoes_temperatura.celsius_para_fahrenheit(celsius)

    print()
    print(f"Resultado = {resultado:.2f} F")


def converte_fahrenheit_para_celsius():
    fahrenheit = float(input("Programa para converter a temperatura de F: "))
    resultado = funcoes_temperatura.fahrenheit_para_celsius(fahrenheit)

    print()
    print(f"Resultado = {resultado:.2f} C")

while True:
    print("Programa para converter temperatura")    
    print()
    print("OPÇÕES")
    print("1-Converte C para F")
    print("2-Converte F para C")
    print("0-Sair")
    print()
    opcao = int(input(" Informe a opção desejada: "))

    if opcao == 1:
        converte_celsius_para_fahrenheit()
    elif opcao == 2:
        converte_fahrenheit_para_celsius()
    elif opcao == 0:
        break