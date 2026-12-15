# Gabarito P2-08 — Múltiplos de 3 entre 1 e 30
#     python3 exercicios/gabaritos/p2_08_multiplos_de_3.py

quantidade = 0
for numero in range(1, 31):
    if numero % 3 == 0:
        print(numero)
        quantidade = quantidade + 1
print("Quantidade de múltiplos de 3:", quantidade)

# Alternativa: range com passo 3 -> list(range(3, 31, 3))
