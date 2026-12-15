# Módulo 09 — para ... em intervalo()  ->  for ... in range()
#     python3 09-repeticao/07_para_intervalo.py
#
# Português estruturado:              Python:
#   para numero em intervalo(1, 6):     for numero in range(1, 6):
#       escrever(numero)                    print(numero)
#
# range(início, fim) vai do início até fim - 1: O FIM NÃO ENTRA.
# O for cuida sozinho do início, da condição e da atualização.

for numero in range(1, 6):
    print(numero)

print("---")
print(list(range(1, 6)))       # [1, 2, 3, 4, 5]   -> o 6 não entra
print(list(range(5)))          # [0, 1, 2, 3, 4]   -> começa em 0 se o início for omitido
print(list(range(0, 11, 2)))   # [0, 2, 4, 6, 8, 10] -> o terceiro número é o passo
print(list(range(5, 0, -1)))   # [5, 4, 3, 2, 1]   -> passo negativo: regressiva
