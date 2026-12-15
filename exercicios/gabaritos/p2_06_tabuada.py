# Gabarito P2-06 — Tabuada de um número digitado
#     python3 exercicios/gabaritos/p2_06_tabuada.py

numero = int(input("Tabuada de: "))
for i in range(1, 11):
    print(numero, "x", i, "=", numero * i)
