# Apresentação
print("Programa para demonstrar desconto")
print()
# Entrada de dados
idade = float(input("Informe a sua idade: "))
valor = float(input("Informe o valor da compra: "))
# Processamento e saidas
if idade >45:
    valor_f = valor-(valor*45)/100
    print(valor_f)
else:
    valor_f = valor-(valor*idade)/100