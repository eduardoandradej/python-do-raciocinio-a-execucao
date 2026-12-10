# Gabarito 3 — Cálculo de pendências (dados fictícios)
#     python3 exercicios/gabaritos/ex03_pendencias.py

recebidos = 45
concluidos = 33

pendencias = recebidos - concluidos
percentual = concluidos / recebidos * 100

print("Pendências:", pendencias)                    # 12
print("Concluído:", round(percentual, 1), "%")      # 73.3 %
