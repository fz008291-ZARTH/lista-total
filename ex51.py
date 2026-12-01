#Faça um algoritmo para auxiliar na identificação dos requisitos de serviço 
# militar obrigatório para uma pessoa. O algoritmo deve solicite o sexo e a idade dessa
# pessoa e mostrar as seguintes mensagens:
#a. Para mulheres: Mulheres não precisam fazer o alistamento militar obrigatório
#b. Para homens com 18 anos: Você deve fazer o alistamento militar neste ano
#c. Para homens com mais de 18 anos: Você deve ter feito o alistamento militar há X anos 
#(com X representando há quanto tempo ele deve ter feito o alistamento militar)
#d. Para homens com menos de 18 anos: Você deverá fazer o alistamento militar daqui a X anos 
#(com X representando o tempo que falta para que ele faça o seu alistamento)
sexo = input("Informe m para masculino e f para feminino: ")
if sexo == "f":
    print("Voce não precisa fazer o alistamento")
elif sexo == "m":
    idade = int(input("Informe sua idade: "))
    if idade == 18:
        print("Você deve fazer o alistamento militar neste ano")
    elif idade < 18:
        print(f"VOce deve fazer o alistamento militar daqui a {18-idade} anos")
    elif idade > 18:
        print(f"Voce deve ter feito o alistamento militar há {abs(18-idade)} anos")