# Uma função que chama outra: peças pequenas formam peças maiores.
#     python3 14-funcoes/06_funcao_que_chama_outra.py

def soma(numeros):
    total = 0
    for numero in numeros:
        total = total + numero
    return total

def media_lista(numeros):
    if len(numeros) == 0:
        return 0
    return soma(numeros) / len(numeros)   # usa a função soma

tempos = [42, 35, 58, 27]
print("Soma:", soma(tempos))
print("Média:", media_lista(tempos))
print("Média de lista vazia:", media_lista([]))
