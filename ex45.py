#Faça um algoritmo que solicite a idade de um atleta e que apresente a categoria na 
# qual ele se encaixa. As categorias são:
# a. Pré-mirim: até 5 anos
# b. Mirim: de 6 a 7 anos
# c. Infantil: de 8 a 11 anos
# d. Infanto: de 12 a 15 anos
# e. Juvenil: de 16 a 17 anos
# f. Adulto: 18 anos ou mais
idade = int(input("Informe a sua idade: "))
if idade <= 5:
    print("Pré-mirim")
elif idade <=7:
    print("Mirim")
elif idade <=11:
    print("Infantil")
elif idade <=15:
    print("Infanto")
elif idade <=17:
    print("Juvenil")
else:
    print("Adulto")