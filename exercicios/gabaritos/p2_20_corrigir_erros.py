# Gabarito P2-20 — Programa corrigido (eram 4 erros)
#     python3 exercicios/gabaritos/p2_20_corrigir_erros.py
#
# 1. "for i in range(3)"        -> faltavam os dois-pontos          (SyntaxError)
# 2. "lista.adicionar(valor)"   -> em Python é append               (AttributeError)
# 3. "Total = Total + valor"    -> a variável criada foi "total"    (NameError)
# 4. "total / len(Lista)"       -> a lista se chama "lista"         (NameError)

lista = []
total = 0
valores = [8, 12, 10]           # no exercício original vinham do teclado
for i in range(3):
    valor = valores[i]
    lista.append(valor)
    total = total + valor
print("Lista:", lista)
print("Média:", total / len(lista))
