# Um provedor de acesso à internet disponibiliza aos seus clientes um plano com 
# mensalidade de R$55,00 e uma franquia de 100GB/mês. Caso o cliente ultrapasse essa quantidade, 
# é cobrado o valor de R$5,00 por GB que ultrapassou a franquia.
# Construa um algoritmo para auxiliar o provedor a calcular a conta mensal de um cliente desse plano. 
# Para isso, solicite o valor consumido e apresente, ao final, o valor total a ser pago.
valor = float(input("Informe a quantidade de dados utilizada: "))
if valor <= 100:
    print("O valor da sua mensalidade é R$55.00")
else:
    valor2 = valor-100
    print(f"O valor da sua mensalidade é: R${(valor2*5)+55:.2f}")