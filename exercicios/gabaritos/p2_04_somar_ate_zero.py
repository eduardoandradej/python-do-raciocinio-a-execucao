# Gabarito P2-04 — Somar valores até digitar 0
#     python3 exercicios/gabaritos/p2_04_somar_ate_zero.py

soma = 0
valor = int(input("Valor (0 para encerrar): "))
while valor != 0:
    soma = soma + valor
    valor = int(input("Valor (0 para encerrar): "))
print("Soma:", soma)
