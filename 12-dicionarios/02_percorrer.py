# Módulo 12 — Percorrer um dicionário
#     python3 12-dicionarios/02_percorrer.py
#
# Notas fictícias de uma capacitação: nome -> nota.

notas = {"Participante A": 8.5, "Participante B": 6.0, "Participante C": 9.5}

# Percorrer as chaves
for nome in notas:
    print(nome)

# Percorrer chave e valor juntos com items()
for nome, nota in notas.items():
    print(nome, "tirou", nota)

# A maior nota num dicionário
maior_nome = ""
maior_nota = -1
for nome, nota in notas.items():
    if nota > maior_nota:
        maior_nome = nome
        maior_nota = nota
print("Maior nota:", maior_nota, "de", maior_nome)
