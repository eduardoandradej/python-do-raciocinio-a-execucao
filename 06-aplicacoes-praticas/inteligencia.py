# Módulo 06 — Inteligência: qualidade do preenchimento de um registro
# DEMONSTRAÇÃO PRINCIPAL A
#     python3 06-aplicacoes-praticas/inteligencia.py
#
# Registro fictício. O programa verifica se os campos estão PREENCHIDOS.
# A presença de um campo não comprova veracidade, credibilidade ou relevância:
# isso continua sendo avaliação do profissional.

# ===== DADOS FICTÍCIOS — altere aqui =====
identificador = "TREINO-001"
fonte = ""                 # vazio = não preenchido
data = "2026-12-01"
# =========================================

# strip() remove espaços nas pontas: "   " vira "" (vazio).
# Um texto vazio vale False numa condição; um texto com conteúdo vale True.
if identificador.strip() and fonte.strip() and data.strip():
    print("Campos preenchidos; revisar conteúdo.")
else:
    print("Solicitar complementação do registro.")
    if not identificador.strip():
        print("- falta: identificador")
    if not fonte.strip():
        print("- falta: fonte")
    if not data.strip():
        print("- falta: data")
