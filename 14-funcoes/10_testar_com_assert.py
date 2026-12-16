# Testar a função com assert: conferir com valores que você JÁ SABE a resposta.
#     python3 14-funcoes/10_testar_com_assert.py

def soma(numeros):
    total = 0
    for numero in numeros:
        total = total + numero
    return total

def situacao(nota, frequencia):
    if (nota >= 7) and (frequencia >= 75):
        return "aprovado"
    else:
        return "reprovado"

# assert <condição>: se for True, segue em silêncio; se for False, para com AssertionError.
assert soma([7, 9, 5, 8]) == 29
assert soma([]) == 0
assert situacao(8, 80) == "aprovado"
assert situacao(8, 60) == "reprovado"
assert situacao(7, 75) == "aprovado"      # caso de fronteira: exatamente no limite
print("Todos os testes passaram.")

# Mudança ao vivo: troque >= por > em situacao e execute de novo.
# O teste de fronteira falha: AssertionError, na linha do assert situacao(7, 75).
