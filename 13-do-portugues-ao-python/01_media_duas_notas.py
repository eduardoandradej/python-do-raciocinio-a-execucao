# Módulo 13 — Lado a lado: média de duas notas
#     python3 13-do-portugues-ao-python/01_media_duas_notas.py
#
# Português estruturado:                    Python:
#   nota1 = real(leia())                      nota1 = float(input("Nota 1: "))
#   nota2 = real(leia())                      nota2 = float(input("Nota 2: "))
#   media = (nota1 + nota2) / 2               media = (nota1 + nota2) / 2
#   se media >= 7:                            if media >= 7:
#       escreva("Aprovado")                       print("Aprovado")
#   senão:                                    else:
#       escreva("Em recuperação")                 print("Em recuperação")
#
# Atenção: input() devolve TEXTO. Sem o float(), "7" + "8" daria "78".
# Use ponto como separador decimal: 7.5

nota1 = float(input("Nota 1: "))
nota2 = float(input("Nota 2: "))

media = (nota1 + nota2) / 2
print("Média:", media)

if media >= 7:
    print("Aprovado")
else:
    print("Em recuperação")
