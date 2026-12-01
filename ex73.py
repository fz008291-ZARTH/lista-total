import math
def temperatura_cafe(tempo):
    temperatura = (temp_cafeteira - temp_ambiente)*math.exp(-0.008*tempo) + temp_ambiente
    return temperatura

temp_cafeteira = float(input("Informe a temperatura do café na cafeteira: "))
temp_ambiente = float(input("Informe a temperatura ambiente: "))
tempo = float(input("Informe o tempo que o café esta na xicara:"))

tempo_cafe = temperatura_cafe(tempo)

print(f"A temperatura do exata do café na xixara é: {tempo_cafe:.2f}C ")