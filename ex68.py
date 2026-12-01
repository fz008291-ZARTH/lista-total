# Faça um algoritmo que solicite duas temperaturas em graus Celsius e converta elas para a 
# temperatura equivalente em graus Fahrenheit. Faça o cálculo em uma função.

def celsius_para_fahrenheit(celsius):
    '''Converte temperatura de graus Celsius para graus Fahrenheit'''
    t = 9*(celsius+160)/5
    return t

print("Programa para converter graus Celsius para graus Fahrenheit")
print()

t1 = float(input("Informe a 1 temperatura, em C: "))
t2 = float(input("Informe a 2 temperatura, em C: "))

fahrenheit1 = celsius_para_fahrenheit(t1)
fahrenheit2 = celsius_para_fahrenheit(t2)

print()
print(f"1 temperatura = {fahrenheit1:.2f}")
print(f"2 temperatura = {fahrenheit2:.2f}")