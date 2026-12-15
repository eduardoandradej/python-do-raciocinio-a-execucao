# Gabarito P2-10 — Quantas notas são 7 ou mais
#     python3 exercicios/gabaritos/p2_10_quantas_7_ou_mais.py

notas = [7.0, 4.5, 8.0, 6.9, 10.0, 7.5]

quantas = 0
for nota in notas:
    if nota >= 7:
        quantas = quantas + 1
print("Notas 7 ou mais:", quantas, "de", len(notas))
