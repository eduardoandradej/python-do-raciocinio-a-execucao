# Gabarito P2-05 — Média de notas até digitar -1
#     python3 exercicios/gabaritos/p2_05_media_sentinela.py
#
# Por que -1 e não 0? Porque 0 é uma nota possível. A sentinela precisa ser
# um valor que NUNCA seria um dado válido.

quantidade = 0
soma = 0
nota = float(input("Nota (-1 para encerrar): "))
while nota != -1:
    quantidade = quantidade + 1
    soma = soma + nota
    nota = float(input("Nota (-1 para encerrar): "))

if quantidade > 0:
    print("Notas lidas:", quantidade)
    print("Média:", round(soma / quantidade, 2))
else:
    print("Nenhuma nota informada.")
