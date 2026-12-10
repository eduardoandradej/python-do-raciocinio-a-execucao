# Módulo 06 — Aplicação: Operacional (PROGRAMA PRINCIPAL AO VIVO nº 1)
# Problema: checklist ADMINISTRATIVO de equipamentos e materiais
# para uma atividade previamente planejada (ação preventiva em evento público fictício).
# O programa apenas confere itens; a liberação é decisão da chefia responsável.

# ===== DADOS FICTÍCIOS — altere aqui =====
radio_testado = True
kit_primeiros_socorros = True
ordem_de_servico_impressa = False
combustivel_percentual = 40
# =========================================

combustivel_suficiente = combustivel_percentual >= 50
itens_essenciais = radio_testado and kit_primeiros_socorros and ordem_de_servico_impressa

print("Checklist — Ação preventiva (exemplo fictício)")
print("Rádio testado:", radio_testado)
print("Kit de primeiros socorros:", kit_primeiros_socorros)
print("Ordem de serviço impressa:", ordem_de_servico_impressa)
print("Combustível:", combustivel_percentual, "%")
print()

if itens_essenciais and combustivel_suficiente:
    print("Checklist administrativo concluído.")
elif itens_essenciais:
    print("Itens conferidos. Pendência: abastecer o veículo.")
else:
    print("Itens essenciais pendentes:")
    if not radio_testado:
        print("- testar o rádio")
    if not kit_primeiros_socorros:
        print("- providenciar kit de primeiros socorros")
    if not ordem_de_servico_impressa:
        print("- imprimir a ordem de serviço")
    if not combustivel_suficiente:
        print("- abastecer o veículo")
