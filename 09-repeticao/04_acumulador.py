# Módulo 09 — Acumulador: somar de 1 a 5
#     python3 09-repeticao/04_acumulador.py
#
# CONTADOR   -> conta quantas vezes algo aconteceu: contador = contador + 1
# ACUMULADOR -> vai somando valores:                soma = soma + valor
# O acumulador começa em 0, o "elemento neutro" da soma.

numero = 1
soma = 0

while numero <= 5:
    soma = soma + numero
    print("numero =", numero, "| soma =", soma)    # teste de mesa impresso pelo próprio programa
    numero = numero + 1

print("Soma de 1 a 5:", soma)
