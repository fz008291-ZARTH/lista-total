# Faça um algoritmo que solicite a sigla de um estado brasileiro e 
# que devolva para o usuário a que região 
# (sul, centro-oeste, norte, …) ele pertence.
regioes = {
    "Sul": ["PR", "SC", "RS"],
    "Sudeste": ["SP", "RJ", "MG", "ES"],
    "Centro-Oeste": ["MT", "MS", "GO", "DF"],
    "Nordeste": ["BA", "SE", "AL", "PE", "PB", "RN", "CE", "PI", "MA"],
    "Norte": ["AM", "RR", "AP", "PA", "TO", "RO", "AC"],
}

# Solicita a sigla do estado e converte para letras maiúsculas
sigla = input("Digite a sigla de um estado brasileiro (ex: RS): ").strip().upper()

# Procura a sigla no dicionário
encontrou = False
for regiao, estados in regioes.items():
    if sigla in estados:
        print(f"O estado {sigla} pertence à região **{regiao}**.")
        encontrou = True
        break

# Caso a sigla não seja encontrada
if not encontrou:
    print("Sigla inválida. Digite uma sigla de estado válida com 2 letras.")