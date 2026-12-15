# Módulo 11 — Tupla: vários valores entre parênteses
#     python3 11-tuplas/01_tupla.py
#
# A tupla parece uma lista, mas usa ( ) e NÃO PODE SER ALTERADA depois de criada.
# Use-a para dados que formam um conjunto fixo: um registro, uma coordenada, uma data.

registro = ("PR-0042", "2026-12-01", "Unidade Alfa")    # dados fictícios

print(registro)
print(registro[0])           # índice, como na lista
print(len(registro))         # tamanho, como na lista

# Tentar alterar gera erro. O try/except mostra a mensagem sem interromper o programa.
try:
    registro[0] = "PR-9999"
except TypeError as erro:
    print("Não foi possível alterar:", erro)

# Compare com uma lista, que aceita alteração:
lista = ["PR-0042", "2026-12-01", "Unidade Alfa"]
lista[0] = "PR-9999"
print(lista)
