# A concessionária de energia elétrica de uma região calcula o valor da conta 
# de energia elétrica com base na quantidade de energia consumida durante o mês. 
# Como forma de incentivo à redução do consumo, clientes que consomem 150kWh ou 
# menos no mês se encaixam em uma tarifa mais baixa, enquanto 
# clientes que consomem mais do que isso pagam a tarifa normal.
# Construa um algoritmo que solicite a quantidade de energia consumida durante o mês e 
# que calcule o valor da conta de energia;
consumo = float(input("Informe o consumo: "))
if consumo <= 150:
    print(f"O valor da conta é: {consumo*0.9568:.2f}")
else:
    print(f"O valor da conta é: {consumo*1.0674:.2f}")