# Gabarito P2-15 — Lista de tuplas: menor tempo e de qual equipe
#     python3 exercicios/gabaritos/p2_15_menor_tempo.py

atendimentos = [("Equipe 1", 22), ("Equipe 2", 15), ("Equipe 3", 31), ("Equipe 4", 18)]

menor_equipe, menor_tempo = atendimentos[0]
for equipe, tempo in atendimentos:
    if tempo < menor_tempo:
        menor_equipe = equipe
        menor_tempo = tempo
print("Menor tempo:", menor_tempo, "min, da", menor_equipe)
