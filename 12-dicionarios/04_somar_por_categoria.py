# Módulo 12 — Somar por categoria
#     python3 12-dicionarios/04_somar_por_categoria.py
#
# Situação fictícia: horas de capacitação registradas por área.
# Cada registro é uma tupla (área, horas). O dicionário acumula as horas de cada área.

registros = [
    ("Gestão", 8),
    ("Perícia", 12),
    ("Gestão", 4),
    ("Inteligência", 6),
    ("Perícia", 3),
]

horas_por_area = {}
for area, horas in registros:
    horas_por_area[area] = horas_por_area.get(area, 0) + horas

for area, total in horas_por_area.items():
    print(area, "->", total, "h")
