# No Brasil, para poder votar em uma eleição, uma pessoa deve ter 16 anos ou mais. 
# Construa um algoritmo que permita identificar se uma pessoa já pode votar. 
# O algoritmo deve solicitar o ano de nascimento dessa pessoa, calcular a sua idade 
# (calculando 2026 menos o ano informado como ano de nascimento) e 
# mostrar uma mensagem que indica se a pessoa pode votar ou se não pode votar.
nascimento = int(input("Informe o ano do seu nascimento: "))
idade = 2026-nascimento
if idade < 16:
    print(f"Você tem {idade:.0f} anos e não pode votar.")
else:
    print(f"Você tem {idade:.0f} anos e já pode votar.")