# Módulo 06 — Perícia Criminal: conferência documental (complementar)
#     python3 06-aplicacoes-praticas/pericia.py
#
# Campos fictícios de identificação, registro e acondicionamento de um material.
# O programa confere se os campos foram INFORMADOS. Não examina o material,
# não atesta cadeia de custódia e não produz conclusão pericial.

# ===== DADOS FICTÍCIOS — altere aqui =====
numero_registro = "MAT-TREINO-0815"
identificacao_informada = True
registro_informado = True
acondicionamento_informado = False
# =========================================

print("Conferência documental —", numero_registro)

if identificacao_informada and registro_informado and acondicionamento_informado:
    print("Campos informados; conferir conteúdo.")
else:
    print("Necessária conferência documental.")
    if not identificacao_informada:
        print("- identificação")
    if not registro_informado:
        print("- registro")
    if not acondicionamento_informado:
        print("- acondicionamento")
