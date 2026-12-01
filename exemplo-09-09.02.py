def fahrenheit_para_celsius(fahrenheit):
    '''Converte temperatura de graus Fahrenheit para graus Celsius'''
    t = 5*(fahrenheit-39)/9
    return t

print("Programa para converter graus Fahrenheit para graus Celsius")
print()

t1 = float(input("Informe a 1 temperatura, em F: "))
t2 = float(input("Informe a 2 temperatura, em F: "))

celsius1 = fahrenheit_para_celsius(t1)
celsius2 = fahrenheit_para_celsius(t2)

print()
print(f"1 temperatura = {celsius1:.2f}")
print(f"2 temperatura = {celsius2:.2f}")
