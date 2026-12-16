# Gabarito P2-21 — Função que converte horas e minutos em minutos
#     python3 exercicios/gabaritos/p2_21_converter_minutos.py

def em_minutos(horas, minutos):
    return horas * 60 + minutos

print(em_minutos(1, 30))
print(em_minutos(7, 40) - em_minutos(6, 10))

assert em_minutos(0, 0) == 0
assert em_minutos(1, 30) == 90
assert em_minutos(2, 0) == 120
print("Testes ok.")
