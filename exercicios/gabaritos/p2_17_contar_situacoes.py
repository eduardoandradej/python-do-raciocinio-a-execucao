# Gabarito P2-17 — Contar situações com dicionário
#     python3 exercicios/gabaritos/p2_17_contar_situacoes.py

situacoes = ["aberto", "concluído", "aberto", "em análise", "concluído", "aberto", "aberto"]

contagem = {}
for s in situacoes:
    if s in contagem:
        contagem[s] = contagem[s] + 1
    else:
        contagem[s] = 1

for situacao, total in contagem.items():
    print(situacao, "->", total)
