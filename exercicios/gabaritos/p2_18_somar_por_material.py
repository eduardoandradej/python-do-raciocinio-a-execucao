# Gabarito P2-18 — Somar quantidades por material
#     python3 exercicios/gabaritos/p2_18_somar_por_material.py

entradas = [("papel A4", 10), ("toner", 2), ("papel A4", 5), ("caneta", 50), ("toner", 1)]

estoque = {}
for material, qtd in entradas:
    estoque[material] = estoque.get(material, 0) + qtd

for material, total in estoque.items():
    print(material, "->", total)

# Qual material teve mais unidades?
mais_material = ""
mais_qtd = 0
for material, total in estoque.items():
    if total > mais_qtd:
        mais_material = material
        mais_qtd = total
print("Mais unidades:", mais_material, "(" + str(mais_qtd) + ")")
