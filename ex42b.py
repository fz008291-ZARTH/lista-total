# A concessionária de água de uma região calcula o valor da conta de água com base na 
# quantidade de litros consumidos durante o mês. Como forma de incentivo à redução do consumo, 
# clientes que consomem 12000 litros ou menos no mês se encaixam em uma tarifa mais baixa, 
# enquanto clientes que consomem mais do que isso pagam a tarifa normal.
# Construa um algoritmo que solicite a quantidade de litros de água consumidos durante o mês e 
# que calcule o valor da conta de água;
consumo = float(input("Informe o consumo: "))
if consumo <= 12000:
    print(f"O valor da conta é: {consumo*0.0052:.2f}")
else:
    print(f"O valor da conta é: {consumo*0.0073:.2f}")