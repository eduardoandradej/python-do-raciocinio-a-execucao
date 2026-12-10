# Módulo 03 — Tipos de dados
# type() informa o tipo de um valor.
#     python3 03-variaveis-e-tipos/02_tipos.py

print(type(15))      # int       -> número inteiro
print(type(12.5))    # float     -> número com parte decimal
print(type("A"))     # str       -> texto; Python não tem tipo "char": "A" é uma str de tamanho 1
print(type(True))    # bool      -> verdadeiro ou falso
print(type(None))    # NoneType  -> ausência de valor

# A grande provocação: número ou texto?
print(10 + 10)       # números: o + SOMA
print("10" + "10")   # textos:  o + JUNTA (concatena)

# "=" atribui; "==" compara.
pendencias = 3               # atribuição: associe 3 ao nome pendencias
print(pendencias == 3)       # comparação: pendencias é igual a 3?  -> True
print(10 == "10")            # o número 10 é igual ao texto "10"?   -> False
