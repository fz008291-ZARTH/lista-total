#Conhecendo estes detalhes, construa um algoritmo em que o usuário informe o 
# formato do pacote (se retangular ou cilíndrico), o peso físico e demais 
# informações necessárias para calcular o peso cúbico 
# (dimensões do retângulo ou do cilindro, conforme opção do usuário). 
# Em seguida, calcule o seu peso cúbico e informe ao usuário se os custos serão calculados 
# considerando-se o peso físico ou o peso cúbico (se for o peso cúbico, 
# apresente também qual foi o peso cúbico calculado).
forma = str(input("Informe se o pacote é retangular ou cilindrico: "))
peso_fisico = float(input("Informe o peso fisico: "))
if forma == "retangular":
    altura = float(input("Informe a altura do pacote: "))
    largura = float(input("Informe a largura do pacote: "))
    comprimento = float(input("Informe o comprimento do pacote: "))
    peso_cubico = altura*largura*comprimento/6000
    if peso_cubico > peso_fisico:
        print(f"Os custos serão calculados considerando o *peso cúbico*: {peso_cubico:.2f}")
    else:
        print(f"Os custos serão calculados considerando o *peso físico*: {peso_fisico:.2f}")
elif forma == "cilindrico":
    raio = float(input("Informe o raio do cilindro: "))
    comprimento = float(input("Informe o comprimento: "))
    peso_cubico = (4 * raio**2 *comprimento)/6000
    if peso_cubico > peso_fisico:
        print(f"Os custos serão calculados considerando o *peso cúbico*: {peso_cubico:.2f}")
    else:
        print(f"Os custos serão calculados considerando o *peso físico*: {peso_fisico:.2f}")