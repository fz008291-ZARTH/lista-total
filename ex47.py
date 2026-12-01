# Faça um algoritmo que calcule o índice de massa corporal (IMC) e informe se o resultado 
# está na faixa normal ou não, segundo a O.M.S.
# A fórmula para calcular o Índice de Massa Corporal é: peso / altura².
# Segundo a O.M.S., o índice normal é entre 18,5 e 25. 
# Valores abaixo disso são considerados abaixo do peso recomendado.
# Valores superiores são considerados acima do peso recomendado.
altura = float(input("Informe sua altura: "))
peso = float(input("Informe seu peso: "))
imc = peso/(altura**2)
if imc > 25:
    print(f"Seu IMC é {imc:.2f} e está acima do peso recomendado")
elif imc < 18.5:
    print(f"Seu IMC é {imc:.2f} e está abaixo do peso recomendado")
else:
    print(f"Seu IMC é {imc:.2f} e está normal")