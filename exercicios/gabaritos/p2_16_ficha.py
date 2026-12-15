# Gabarito P2-16 — Ficha com dicionário
#     python3 exercicios/gabaritos/p2_16_ficha.py

ficha = {"curso": "Capacitação Básica", "vagas": 30, "inscritos": 27}

print("Vagas restantes:", ficha["vagas"] - ficha["inscritos"])
ficha["inscritos"] = 30                 # altera
ficha["situacao"] = "lotado"            # inclui
print(ficha)
print("local" in ficha)
print(ficha.get("local", "a definir"))
