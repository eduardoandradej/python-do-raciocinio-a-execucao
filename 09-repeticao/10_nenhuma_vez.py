# Módulo 09 — Repetição que não executa nenhuma vez
#     python3 09-repeticao/10_nenhuma_vez.py
#
# O while testa a condição ANTES da primeira volta.
# Se ela já começa falsa, o bloco nunca executa.

contador = 10

while contador <= 5:
    print("Esta linha nunca aparece.")
    contador = contador + 1

print("O laço terminou sem nenhuma volta. contador =", contador)

# E o for com um intervalo vazio também não executa:
for i in range(5, 1):
    print("Nem esta.")
print("range(5, 1) está vazio:", list(range(5, 1)))
