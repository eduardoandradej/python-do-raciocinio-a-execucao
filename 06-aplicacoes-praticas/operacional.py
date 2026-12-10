# Módulo 06 — Operacional: checklist administrativo de materiais (complementar)
#     python3 06-aplicacoes-praticas/operacional.py
#
# Atividade previamente planejada e fictícia. O programa apenas confere itens;
# não autoriza saída nem qualquer ação operacional — isso cabe à chefia responsável.

# ===== DADOS FICTÍCIOS — altere aqui =====
documentos_conferidos = True
radio_conferido = False
materiais_conferidos = True
combustivel_percentual = 40
# =========================================

combustivel_suficiente = combustivel_percentual >= 50
itens_ok = documentos_conferidos and radio_conferido and materiais_conferidos

if itens_ok and combustivel_suficiente:
    print("Checklist completo.")
elif itens_ok:
    print("Itens conferidos. Pendência: abastecer o veículo.")
else:
    print("Conferir os itens faltantes.")
    if not documentos_conferidos:
        print("- documentos")
    if not radio_conferido:
        print("- rádio")
    if not materiais_conferidos:
        print("- materiais")
    if not combustivel_suficiente:
        print("- combustível abaixo de 50%")
