# Construa um algoritmo que solicite o ano de nascimento de 
# uma pessoa e que informe a que geração ela pertence. Caso seja informado um valor não 
# existente na planilha, exiba a geração como “sem classificação”.
idade = int(input("Informe o ano do seu nascimento: "))
if idade <=1939:
    print("Sem classificação")
elif idade <=1959:
    print("Geração Baby Boomer")
elif idade <=1979:
    print("Geração X")
elif idade <=1994:
    print("Geração Y")
elif idade <=2009:
    print("Geração Z")
elif idade <=2024:
    print("Geração Alpha")
else:
    print("Geração Beta")