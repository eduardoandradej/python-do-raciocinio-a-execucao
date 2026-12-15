# Gabarito P2-12 — Ler N valores para uma lista e mostrar em ordem inversa
#     python3 exercicios/gabaritos/p2_12_ler_para_lista.py

quantos = int(input("Quantos valores? "))
valores = []
for i in range(quantos):
    valores.append(int(input("Valor " + str(i + 1) + ": ")))

print("Lista:", valores)
print("Tamanho:", len(valores))
for i in range(len(valores) - 1, -1, -1):     # do último índice até o 0
    print(valores[i])
