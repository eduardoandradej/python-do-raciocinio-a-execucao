# Módulo 11 — Lista de tuplas: uma tabela
#     python3 11-tuplas/03_lista_de_tuplas.py
#
# Cada tupla é uma linha (nome, nota). A lista guarda todas as linhas.
# Dados fictícios de uma capacitação.

resultados = [
    ("Participante A", 8.5),
    ("Participante B", 6.0),
    ("Participante C", 9.5),
    ("Participante D", 7.0),
]

# Percorrer, desempacotando cada tupla
for nome, nota in resultados:
    print(nome, "->", nota)

# A maior nota e de quem é
maior_nome, maior_nota = resultados[0]
for nome, nota in resultados:
    if nota > maior_nota:
        maior_nome = nome
        maior_nota = nota

print("Maior nota:", maior_nota, "de", maior_nome)
