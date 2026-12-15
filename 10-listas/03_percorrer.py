# Módulo 10 — Percorrer uma lista
#     python3 10-listas/03_percorrer.py
#
# O for visita cada valor da lista, um de cada vez, na ordem.

unidades = ["Alfa", "Bravo", "Charlie"]

for unidade in unidades:
    print("Conferindo a unidade", unidade)

# Quando precisamos também da POSIÇÃO, percorremos os índices:
for i in range(len(unidades)):
    print("Posição", i, "->", unidades[i])
