# Construa um algoritmo que solicite a idade de 3 atletas diferentes e que determine à 
# que categoria este atleta pertence. Utilize a lista de categorias utilizada na questão 45. 
# A parte responsável por converter a idade em uma categoria deve ser executada dentro de uma função.
def determina_categoria(idade):
    if idade <= 5:
        return "Pré-mirim"
    elif idade <=7:
        return "Mirim"
    elif idade <=11:
        return "Infantil"
    elif idade <=15:
        return "Infanto"
    elif idade <=17:
        return "Juvenil"
    else:
        return "Adulto"

idade1 = int(input("Informe a primeira idade: "))
idade2 = int(input("Informe a segunda idade: "))
idade3 = int(input("Informe a terceira idade: "))

categoria1 = determina_categoria(idade1)
categoria2 = determina_categoria(idade2)
categoria3 = determina_categoria(idade3)

print(f"A categoria do primeiro atleta é: {categoria1}")
print(f"A categoria do segundo atleta é: {categoria2}")
print(f"A categoria do terceiro atleta é: {categoria3}")