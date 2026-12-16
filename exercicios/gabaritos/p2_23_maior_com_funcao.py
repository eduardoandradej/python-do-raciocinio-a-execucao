# Gabarito P2-23 — Função com repetição: o maior valor sem max()
#     python3 exercicios/gabaritos/p2_23_maior_com_funcao.py

def maior(numeros):
    resultado = numeros[0]          # começa pelo primeiro elemento, não por 0
    for n in numeros:
        if n > resultado:
            resultado = n
    return resultado

print(maior([42, 35, 58, 27]))
print(maior([-5, -1, -8]))

assert maior([42, 35, 58, 27]) == 58
assert maior([-5, -1, -8]) == -1    # começando em 0, o resultado estaria errado
assert maior([7]) == 7
print("Testes ok.")
