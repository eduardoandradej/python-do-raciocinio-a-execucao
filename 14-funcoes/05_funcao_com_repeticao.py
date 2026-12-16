# Uma função com repetição: o return fica FORA do for.
#     python3 14-funcoes/05_funcao_com_repeticao.py

def soma(numeros):
    total = 0
    for numero in numeros:
        total = total + numero
    return total                      # recuo do for: só depois de percorrer a lista toda

print(soma([7, 9, 5, 8]))
print(soma([]))                       # lista vazia: o for não dá nenhuma volta
