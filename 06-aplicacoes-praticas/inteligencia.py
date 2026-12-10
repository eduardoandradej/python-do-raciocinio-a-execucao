# Módulo 06 — Aplicação: Inteligência (material complementar)
# Problema: verificar se os campos de um registro FICTÍCIO foram preenchidos,
# para identificar a necessidade de complementação de informações.
# O programa NÃO avalia o conteúdo, a credibilidade nem a relevância da informação.

# ===== DADOS FICTÍCIOS — altere aqui =====
numero_registro = "RI-2026-0042"
data_do_fato = "2026-03-14"
local = "Setor Norte (fictício)"
descricao = ""                      # vazio = não preenchido
fonte = "Relatório interno"
responsavel_registro = ""
# =========================================

campos_faltantes = 0
print("Registro:", numero_registro)

if data_do_fato == "":
    print("- Falta preencher: data do fato")
    campos_faltantes = campos_faltantes + 1
if local == "":
    print("- Falta preencher: local")
    campos_faltantes = campos_faltantes + 1
if descricao == "":
    print("- Falta preencher: descrição")
    campos_faltantes = campos_faltantes + 1
if fonte == "":
    print("- Falta preencher: fonte")
    campos_faltantes = campos_faltantes + 1
if responsavel_registro == "":
    print("- Falta preencher: responsável pelo registro")
    campos_faltantes = campos_faltantes + 1

print("Campos não preenchidos:", campos_faltantes)

if campos_faltantes == 0:
    print("Situação: preenchimento completo. Segue para análise do profissional.")
elif campos_faltantes <= 2:
    print("Situação: complementação pontual necessária.")
else:
    print("Situação: devolver ao responsável para complementação.")
