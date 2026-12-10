# Módulo 03 — Tipos de dados
# type() informa qual é o tipo de um valor.

quantidade_ocorrencias = 15
distancia_km = 12.5
unidade = "Unidade Alfa"
documentacao_completa = True
resultado_pendente = None

print(type(quantidade_ocorrencias))   # int   -> inteiro
print(type(distancia_km))             # float -> decimal
print(type(unidade))                  # str   -> texto (string)
print(type(documentacao_completa))    # bool  -> verdadeiro/falso
print(type(resultado_pendente))       # NoneType -> ausência de valor

# Python não tem um tipo "char": um único caractere é uma str de tamanho 1.
letra = "A"
print(type(letra), len(letra))

# A grande provocação: número ou texto?
numero = 10
texto = "10"
print(10 + 10)       # soma de números
print("10" + "10")   # junção (concatenação) de textos

# "=" atribui um valor; "==" compara dois valores.
pendencias = 3                 # atribuição: guarde 3 em "pendencias"
print(pendencias == 3)         # comparação: pendencias é igual a 3?
print(numero == texto)         # 10 (número) é igual a "10" (texto)? Não!
