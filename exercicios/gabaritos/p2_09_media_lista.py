# Gabarito P2-09 — Média de uma lista
#     python3 exercicios/gabaritos/p2_09_media_lista.py

tempos = [12, 18, 25, 9, 16]     # minutos, dados fictícios

soma = 0
for tempo in tempos:
    soma = soma + tempo
print("Média:", soma / len(tempos))
print("Conferência:", sum(tempos) / len(tempos))
