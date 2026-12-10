# Módulo 03 — Variáveis
# Uma variável é um NOME que dá acesso a um VALOR.
# O sinal "=" significa "guarde/associe", e não "é igual a".
# Todos os dados são fictícios.

quantidade_ocorrencias = 15          # número inteiro
distancia_km = 12.5                  # número com parte decimal (use ponto, não vírgula)
unidade = "Unidade Alfa"             # texto
documentacao_completa = True         # verdadeiro ou falso
resultado_pendente = None            # ausência de valor (ainda não há resultado)

print("Unidade:", unidade)
print("Ocorrências registradas:", quantidade_ocorrencias)
print("Distância percorrida (km):", distancia_km)
print("Documentação completa?", documentacao_completa)
print("Resultado:", resultado_pendente)

# O mesmo nome pode passar a apontar para um novo valor.
quantidade_ocorrencias = quantidade_ocorrencias + 1
print("Após um novo registro:", quantidade_ocorrencias)
