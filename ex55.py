# Uma operadora de celular possui 2 planos: o plano básico e o plano completo.
# O plano básico custa R$60,00, com 20GB de internet, ligações ilimitadas e 200 SMS. 
# Neste plano, o cliente pode adicionar o envio de SMS ilimitado, o que fará o plano custar R$70,00.
# O plano completo custa R$95,00, com 50GB de internet, ligações ilimitadas e SMS ilimitados. 
# Neste plano, o cliente pode optar por adicionar o roaming internacional em todos os países, 
# o que fará o plano custar R$125,00.
plano = input("Informe o plano desejado, 1 para basico e 2 para completo: ")
if plano == "1":
    sms = input("Informe se o cliente quer SMS ilimitado, s/n: ")
    if sms == "s":
        print("O plano de celular com SMS ilimitado custa R$70,00")
    else:
        print("O plano de celular ficou em R$60,00")
elif plano == "2":
    roa = input("Informe se o cliente quer adicionar roaming, s/n: ")
    if roa == "s":
        print("O plano de celular com roaming fica em R$125,00")
    else:
        print("O plano de celular ficou em R$95,00")