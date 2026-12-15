# Módulo 12 — Contar com um dicionário
#     python3 12-dicionarios/03_contar.py
#
# Situação fictícia: tipos de documentos recebidos no protocolo durante o dia.
# Queremos saber quantos de cada tipo.

recebidos = ["ofício", "memorando", "ofício", "requisição", "ofício", "memorando"]

contagem = {}
for tipo in recebidos:
    if tipo in contagem:
        contagem[tipo] = contagem[tipo] + 1    # já vimos este tipo: soma 1
    else:
        contagem[tipo] = 1                     # primeira vez: começa em 1
    print("leu", tipo, "->", contagem)         # passo a passo

print("Resultado:", contagem)
