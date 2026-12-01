# Um cinema está exibindo um filme que apenas pode ser assistido por pessoas com 16 anos ou mais. 
# Construa um algoritmo para auxiliar o atendente a identificar se uma pessoa já pode assistir a 
# esse filme. O algoritmo deve solicitar o ano de nascimento dessa pessoa, calcular a sua idade 
# (calculando 2026 menos o ano informado como ano de nascimento) e mostrar uma 
# mensagem que indica se a pessoa pode assistir o filme ou se ela não pode assistir o filme.
nascimento = int(input("Informe o ano do seu nascimento: "))
idade = 2026-nascimento
if idade < 16:
    print(f"Você tem {idade:.0f} anos e não pode assistir o filme.")
else:
    print(f"Você tem {idade:.0f} anos e já pode assistir o filme.")