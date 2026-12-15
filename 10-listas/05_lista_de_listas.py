# Módulo 10 — Lista de listas: uma tabela
#     python3 10-listas/05_lista_de_listas.py
#
# Cada lista interna é uma LINHA. Acesso com dois índices: tabela[linha][coluna].
# Notas fictícias de três participantes em três avaliações.

notas = [
    [8.0, 7.5, 9.0],     # linha 0 -> Participante A
    [6.0, 5.5, 7.0],     # linha 1 -> Participante B
    [9.5, 9.0, 8.5],     # linha 2 -> Participante C
]

print("Participante B, 3ª avaliação:", notas[1][2])

# Repetição dentro de repetição: percorrer linhas e, dentro de cada linha, as colunas
for linha in range(len(notas)):
    for coluna in range(len(notas[linha])):
        print("linha", linha, "coluna", coluna, "->", notas[linha][coluna])

# A média de cada pessoa
nomes = ["A", "B", "C"]
for i in range(len(notas)):
    soma = 0
    for nota in notas[i]:
        soma = soma + nota
    print("Média do participante", nomes[i], "=", round(soma / len(notas[i]), 2))
