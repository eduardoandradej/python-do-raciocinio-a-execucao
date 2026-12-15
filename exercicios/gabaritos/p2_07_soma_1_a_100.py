# Gabarito P2-07 — Somar de 1 a 100 com for
#     python3 exercicios/gabaritos/p2_07_soma_1_a_100.py

soma = 0
for numero in range(1, 101):     # o 101 não entra: vai até 100
    soma = soma + numero
print("Soma de 1 a 100:", soma)
