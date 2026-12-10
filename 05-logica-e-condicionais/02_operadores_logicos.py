# Módulo 05 — Situação 2: condições combinadas
# and = "e"   (todas precisam ser verdadeiras)
# or  = "ou"  (basta uma ser verdadeira)
# not = "não" (inverte o valor)

documentos = True
chaves = True

if documentos and chaves:
    print("Itens conferidos.")
else:
    print("Verificar os itens faltantes.")

# "or": basta UMA alternativa para não se molhar
tenho_guarda_chuva = False
tenho_capa = True
if tenho_guarda_chuva or tenho_capa:
    print("Protegido da chuva.")
else:
    print("Melhor esperar a chuva passar.")

# "not": inverte
estou_atrasado = False
if not estou_atrasado:
    print("Dá tempo de tomar um café.")

# Tabela-verdade do "and" e do "or" calculada pelo próprio Python
print()
print("True  and True  =", True and True)
print("True  and False =", True and False)
print("False and False =", False and False)
print("True  or  False =", True or False)
print("False or  False =", False or False)
print("not True        =", not True)
