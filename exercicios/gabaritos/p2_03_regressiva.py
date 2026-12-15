# Gabarito P2-03 — Contagem regressiva de 10 a 0
#     python3 exercicios/gabaritos/p2_03_regressiva.py

n = 10
while n >= 0:
    print(n)
    n = n - 1
print("Encerrado.")

# Com for: for n in range(10, -1, -1)  (o fim -1 não entra, então o 0 entra)
