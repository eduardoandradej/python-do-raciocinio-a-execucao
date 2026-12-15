# Gabarito P2-11 — Maior e menor valor sem max() e min()
#     python3 exercicios/gabaritos/p2_11_maior_sem_max.py

variacoes = [-3, -8, -1, -5]     # variações de estoque, todas negativas

maior = variacoes[0]             # começar pelo primeiro, não por 0
menor = variacoes[0]
for v in variacoes:
    if v > maior:
        maior = v
    if v < menor:
        menor = v
print("Maior:", maior)
print("Menor:", menor)
