# Módulo 10 — Somar, contar e achar o maior numa lista
#     python3 10-listas/04_media_contar_maior.py
#
# Notas fictícias de uma avaliação de capacitação (0 a 10).

notas = [8.5, 6.0, 9.5, 7.0, 5.5]

# Soma e média: acumulador
soma = 0
for nota in notas:
    soma = soma + nota
media = soma / len(notas)
print("Média:", media)

# Contar: quantas notas são 7 ou mais?
aprovadas = 0
for nota in notas:
    if nota >= 7:
        aprovadas = aprovadas + 1
print("Notas 7 ou mais:", aprovadas)

# O maior valor: comece pelo primeiro e compare com cada um
maior = notas[0]
for nota in notas:
    if nota > maior:
        maior = nota
print("Maior nota:", maior)

# O Python também tem funções prontas para isso:
print("Com funções prontas:", sum(notas) / len(notas), max(notas), min(notas))
