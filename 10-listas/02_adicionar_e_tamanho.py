# Módulo 10 — Lista vazia, adicionar() e tamanho()
#     python3 10-listas/02_adicionar_e_tamanho.py
#
# Português estruturado:         Python:
#   lista = []                     lista = []
#   lista.adicionar(valor)         lista.append(valor)
#   tamanho(lista)                 len(lista)

protocolos = []                          # lista vazia
print("Tamanho inicial:", len(protocolos))

protocolos.append("PR-0001")
protocolos.append("PR-0002")
protocolos.append("PR-0003")
print(protocolos)
print("Tamanho agora:", len(protocolos))

# Montar uma lista com repetição: os quadrados de 1 a 5
quadrados = []
for numero in range(1, 6):
    quadrados.append(numero * numero)
print("Quadrados:", quadrados)
