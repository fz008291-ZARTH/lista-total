import math

def sensor_ntc_para_celsius(resistencia):
    '''Converte a resistencia apresentada por um sensomde tempertura tipo NTC para graus Celsius'''
    temperatura =  1 / (298.15 ** -1 + 3950 ** -1 * math.log10(resistencia / 10000)) - 273.15
    return temperatura


print("Programa para converter a leitura de 3 sensores")
print("para as temperaturas em °C")
print()

r1 = float(input("Informe a resistência medida pelo sensor 1: "))
r2 = float(input("Informe a resistência medida pelo sensor 2: "))
r3 = float(input("Informe a resistência medida pelo sensor 3: "))

temperatura1 = sensor_ntc_para_celsius(r1)
temperatura2 = sensor_ntc_para_celsius(r2)
temperatura3 = sensor_ntc_para_celsius(r3)

print()
print(f"O sensor 1 mediu {temperatura1:.2f}°C")
print(f"O sensor 2 mediu {temperatura2:.2f}°C")
print(f"O sensor 3 mediu {temperatura3:.2f}°C")
