# Módulo 05 — Situação 2: condições combinadas
#     python3 05-logica-e-condicionais/02_operadores_logicos.py
#
# and = "e"   -> todas as condições precisam ser verdadeiras
# or  = "ou"  -> basta uma ser verdadeira (ou ambas)
# not = "não" -> inverte o valor

documentos = True
chaves = True

if documentos and chaves:
    print("Itens conferidos.")
else:
    print("Verificar os itens faltantes.")

print("Ao menos um item:", documentos or chaves)
print("Faltam documentos:", not documentos)

# Tabela-verdade calculada pelo próprio Python
print()
print("True  and True  =", True and True)
print("True  and False =", True and False)
print("True  or  False =", True or False)
print("False or  False =", False or False)
print("not True        =", not True)
