def determina_desconto(valor_compra):
    if valor_compra >=1500:
        return 15
    elif valor_compra >=750:
        return 12
    elif valor_compra >=250:
        return 7
    else:
        return 0

valor_compra  = float(input("Informe o valor da compra: "))

percentual_desconto = determina_desconto(valor_compra)

valor_desconto = valor_compra * percentual_desconto / 100
valor_final = valor_compra - valor_desconto

print()
print(f"Percentual de desconto apicado: {percentual_desconto}%")
print(f"Valor de desconto: R${valor_desconto:.2f}")
print(f"Valor final da compra: R${valor_final:.2f}")