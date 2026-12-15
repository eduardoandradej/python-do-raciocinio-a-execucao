# Módulo 13 — Tipos em Python: type() e input()
#     python3 13-do-portugues-ao-python/02_tipos_e_input.py

print(type(10), type(2.5), type("texto"), type(True))
print(type([1, 2]), type((1, 2)), type({"a": 1}))

valor = input("Digite um número: ")
print("Você digitou", valor, "e o tipo é", type(valor))    # sempre str!

numero = int(valor)
print("Depois de int():", numero, type(numero))
print("O dobro é", numero * 2)
print("Sem converter, valor * 2 daria", valor * 2)          # repete o texto
