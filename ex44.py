#A temperatura ideal para a água de um chimarrão varia entre 65°C e 76°C. 
#Faça um algoritmo que, dada a temperatura da água,
# informe se ela está boa para fazer um chimarrão, se está muito fria ou se está muito quente.
temp = float(input("Informe a temperatura da agua: "))
if temp <65:
    print(" A temeperatura esta baixa")
elif temp >76 :
    print("A temperatura está muito quente")
else:
    print("A temperatura está ok")