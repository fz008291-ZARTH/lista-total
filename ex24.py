distancias = []
for i in range(9):
    distancia = float(input("Apresente a distancia percorida: "))
    distancias.append(distancia)
media = sum(distancias)/len(distancias)
distancias.sort(reverse = True)
print(f"A média das distancias é {media:.2f}km")
for i in distancias:
    print(f"{i:.0f}km")