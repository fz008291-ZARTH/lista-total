# Apresentação
print("Programa para calcular tempo de prova")
print()
# Entrada de dados
tempos = []
for i in range(10):
    tempo = float(input("Informe o tempo de prova: "))
    tempos.append(tempo)
menor = min(tempos)
maior = max(tempos)
media = sum(tempos)/len(tempos)
print(f"O menor tempo é {menor:.2f}")
print(f"O tempo médio é {media:.2f}")
print(f"A diferença de é {maior - menor:.2f}")