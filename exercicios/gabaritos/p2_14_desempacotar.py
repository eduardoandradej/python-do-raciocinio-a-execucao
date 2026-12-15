# Gabarito P2-14 — Tupla e desempacotamento
#     python3 exercicios/gabaritos/p2_14_desempacotar.py

viatura = ("VT-07", 2019, 84500)     # (prefixo, ano, quilometragem) fictícios

prefixo, ano, km = viatura
print("Prefixo:", prefixo)
print("Ano:", ano)
print("Quilometragem:", km)
print("Revisão a cada 10000 km; próxima em:", (km // 10000 + 1) * 10000)
