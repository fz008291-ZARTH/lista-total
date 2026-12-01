# Faça um algoritmo que solicite um número inteiro e que verifique se o número informado é par. 
# Apresente “O número é par” ou “O número é ímpar”, conforme o resultado dessa análise.
import funcoes_par

numero = int(input("Informe um numero inteiro: "))

if funcoes_par.he_par(numero):
    print("O NUMERO É PAR")
else:
    print("O NUMERO É IMPAR")