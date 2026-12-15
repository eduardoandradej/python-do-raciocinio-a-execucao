# Módulo 10 — Ler três números para uma lista
#     python3 10-listas/06_ler_tres_numeros.py
#
# input() devolve texto; int() converte. O for repete a leitura três vezes.

valores = []

for i in range(3):
    valor = int(input("Digite o valor " + str(i + 1) + ": "))
    valores.append(valor)

print("Lista lida:", valores)
print("Soma:", sum(valores))
print("Maior:", max(valores))
