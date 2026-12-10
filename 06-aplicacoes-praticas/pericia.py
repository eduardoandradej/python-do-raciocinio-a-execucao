# Módulo 06 — Aplicação: Perícia Criminal (material complementar)
# Problema: conferir CAMPOS DOCUMENTAIS de identificação, registro e
# acondicionamento de um material fictício.
# O programa NÃO examina o material e NÃO produz conclusão pericial.

# ===== DADOS FICTÍCIOS — altere aqui =====
numero_registro = "MAT-2026-0815"
descricao_material = "Envelope pardo contendo documento (fictício)"
numero_lacre = "L-000981"
embalagem_identificada = True
etiqueta_legivel = False
responsavel_acondicionamento = "Servidor B (fictício)"
# =========================================

identificacao_ok = numero_registro != "" and descricao_material != ""
registro_ok = numero_lacre != "" and responsavel_acondicionamento != ""
acondicionamento_ok = embalagem_identificada and etiqueta_legivel

print("Conferência documental —", numero_registro)
print("Identificação:", identificacao_ok)
print("Registro:", registro_ok)
print("Acondicionamento:", acondicionamento_ok)

if identificacao_ok and registro_ok and acondicionamento_ok:
    print("Campos documentais conferidos.")
else:
    print("Há campos a revisar. Encaminhar ao responsável para conferência.")
