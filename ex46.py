# Construa um algoritmo que solicite a quantidade total de questões de uma 
# avaliação e a quantidade de questões que um aluno acertou. 
# Depois, calcule o percentual de acertos e apresente-o junto com uma mensagem 
# conforme a relação a seguir:
# a. 80% ou mais: “Parabéns!”
# b. 70% ou mais: “Você foi bem, mas estude mais.”
# c. 50% ou mais: “Você precisa estudar mais!”
# d. Outras situações: “Você precisa estudar BEM mais!”
total = float(input("Informe a quantidade de questões na prova: "))
quant = float(input("Informe a quantidade que você acertou: "))
nota = (quant/total)*100
if nota >=80:
    print("Parabéns!")
elif nota >=70:
    print("Você foi bem, mas estude mais.")
elif nota >=50:
    print("Você precisa estudar mais!")
else:
    print("Você precisa estudar BEM mais!")