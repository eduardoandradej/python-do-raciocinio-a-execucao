# Uma função com decisão: cada caminho do if termina num return.
#     python3 14-funcoes/04_funcao_com_decisao.py

def media(nota1, nota2):
    return (nota1 + nota2) / 2

def situacao(nota, frequencia):
    if (nota >= 7) and (frequencia >= 75):
        return "aprovado"
    else:
        return "reprovado"

print(situacao(8, 80))
print(situacao(8, 60))
print(situacao(media(7, 9), 90))      # o argumento é o resultado de outra função
