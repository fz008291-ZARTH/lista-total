# Faça um algoritmo que apresente ao usuário os valores dos planos de internet fornecidos 
# por um provedor. Inicialmente, peça para o usuário escolher entre o 
# plano de internet de 300 Mbps ou 600 Mbps.
# a. Para o plano de 300 Mbps, pergunte se o cliente deseja alugar um roteador ou se irá 
# utilizar um roteador próprio. 
# Com roteador próprio, o valor será R$ 95,00; com roteador alugado, o valor será R$ 105,00.
# b. Para o plano de 600 Mbps, pergunte se o cliente deseja contratar fidelidade. 
# Com fidelidade o valor será R$ 120,00; sem fidelidade, R$ 150,00.
plano = input("Escolha a velocidade que deseja contratar. 300 ou 600:")
if plano == "300":
    rot = input("Informe 1 se vai utilizar roteador próprio ou 2 se quiser alugar: ")
    if rot == "1":
        print("O valor do plano é: R$95,00")
    else:
        print("O valor do plano é: R$105,00")
elif plano == "600":
    fid = input("Informe se deseja fidelidade sim ou não: ")
    if fid == "sim":
        print("O valor do plano com fidelidade é: R$120,00")
    else:
        print("O valor do plano sem fidelidade é: R$150,00")