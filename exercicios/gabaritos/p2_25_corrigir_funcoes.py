# Gabarito P2-25 — Corrigir duas funções: print não é return, e o recuo do return
#     python3 exercicios/gabaritos/p2_25_corrigir_funcoes.py

def soma(numeros):
    total = 0
    for numero in numeros:
        total = total + numero
    return total                    # correção 1: return alinhado com o for (fora do laço)

def media(numeros):
    return soma(numeros) / len(numeros)   # correção 2: return no lugar de print

horas = [4, 8, 6, 10]
print("Soma:", soma(horas))
print("Média:", media(horas))
print("Média + 1:", media(horas) + 1)

assert soma(horas) == 28
assert media(horas) == 7.0
print("Testes ok.")
