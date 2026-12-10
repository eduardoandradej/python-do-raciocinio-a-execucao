# Módulo 03 — Variáveis
# Uma variável é um NOME que referencia um VALOR.
# O sinal "=" significa "associe este nome a este valor" (atribuição).
# Todos os dados são fictícios.
#
# Execute a partir da raiz do repositório:
#     python3 03-variaveis-e-tipos/01_variaveis.py

quantidade_ocorrencias = 15          # número inteiro (int)
distancia_km = 12.5                  # número com parte decimal (float) — use ponto, não vírgula
unidade = "Unidade Alfa"             # texto (str)
documentacao_completa = True         # verdadeiro ou falso (bool)
resultado_pendente = None            # ausência de valor (None)

print("Unidade:", unidade)
print("Ocorrências registradas:", quantidade_ocorrencias)
print("Distância percorrida (km):", distancia_km)
print("Documentação completa?", documentacao_completa)
print("Resultado:", resultado_pendente)
print(type(quantidade_ocorrencias))

# O mesmo nome pode passar a referenciar um novo valor.
quantidade_ocorrencias = quantidade_ocorrencias + 1
print("Após um novo registro:", quantidade_ocorrencias)
