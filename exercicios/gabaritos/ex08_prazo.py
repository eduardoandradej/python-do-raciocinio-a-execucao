# Gabarito 8 — Prazo de atendimento (dados fictícios)
#     python3 exercicios/gabaritos/ex08_prazo.py

prazo_dias = 10
dias_decorridos = 8          # teste com 5, 8, 10 e 12

dias_restantes = prazo_dias - dias_decorridos

if dias_restantes < 0:
    print("Prazo vencido.")
elif dias_restantes <= 2:
    print("Prazo próximo do fim.")
else:
    print("Dentro do prazo.")

# 5 -> Dentro do prazo. | 8 -> Prazo próximo do fim. | 10 -> Prazo próximo do fim. | 12 -> Prazo vencido.
