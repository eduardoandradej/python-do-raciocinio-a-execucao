# Gabarito P2-24 — Função que devolve um dicionário de contagem
#     python3 exercicios/gabaritos/p2_24_contar_com_funcao.py

def contar(itens):
    contagem = {}
    for item in itens:
        contagem[item] = contagem.get(item, 0) + 1
    return contagem

situacoes = ["aberto", "concluído", "aberto", "em análise", "aberto"]
resultado = contar(situacoes)
for situacao, total in resultado.items():
    print(situacao, "->", total)

assert contar([]) == {}
assert contar(["a", "b", "a"]) == {"a": 2, "b": 1}
print("Testes ok.")
