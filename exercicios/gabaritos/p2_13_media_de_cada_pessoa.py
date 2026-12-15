# Gabarito P2-13 — Média de cada pessoa e média geral (lista de listas)
#     python3 exercicios/gabaritos/p2_13_media_de_cada_pessoa.py

nomes = ["Equipe 1", "Equipe 2", "Equipe 3"]
horas = [
    [4, 6, 5, 7],
    [8, 8, 6, 2],
    [3, 5, 4, 4],
]

soma_geral = 0
quantidade_geral = 0
for i in range(len(horas)):
    soma = 0
    for h in horas[i]:
        soma = soma + h
    soma_geral = soma_geral + soma
    quantidade_geral = quantidade_geral + len(horas[i])
    print(nomes[i], "-> média", soma / len(horas[i]), "h")

print("Média geral:", round(soma_geral / quantidade_geral, 2), "h")
