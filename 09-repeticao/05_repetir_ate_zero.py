# Módulo 09 — Repetir até digitar 0 (sentinela)
#     python3 09-repeticao/05_repetir_ate_zero.py
#
# Situação fictícia: somar os materiais recebidos em vários lotes.
# Não sabemos quantos lotes serão: repetimos até a pessoa digitar 0.
# O 0 é a SENTINELA: um valor combinado que significa "parar".

total = 0
quantidade = int(input("Itens do lote (0 para encerrar): "))

while quantidade != 0:
    total = total + quantidade
    quantidade = int(input("Itens do lote (0 para encerrar): "))

print("Total de itens recebidos:", total)
