# Gabarito P2-19 — Tradução de português estruturado para Python
#     python3 exercicios/gabaritos/p2_19_traducao.py
#
#   horas = []                              horas = []
#   total = 0                               total = 0
#   valor = inteiro(leia())                 valor = int(input(...))
#   enquanto valor != 0:                    while valor != 0:
#       horas.adicionar(valor)                  horas.append(valor)
#       total = total + valor                   total = total + valor
#       valor = inteiro(leia())                 valor = int(input(...))
#   se tamanho(horas) > 0:                  if len(horas) > 0:
#       media = total / tamanho(horas)          media = total / len(horas)
#       acima = 0                               acima = 0
#       para h em horas:                        for h in horas:
#           se h > media:                           if h > media:
#               acima = acima + 1                       acima = acima + 1
#       escreva("Média:", media)                print("Média:", round(media, 2))
#       escreva("Acima da média:", acima)       print("Acima da média:", acima)
#   senão:                                  else:
#       escreva("Nada informado.")              print("Nada informado.")

horas = []
total = 0
valor = int(input("Horas (0 para encerrar): "))
while valor != 0:
    horas.append(valor)
    total = total + valor
    valor = int(input("Horas (0 para encerrar): "))

if len(horas) > 0:
    media = total / len(horas)
    acima = 0
    for h in horas:
        if h > media:
            acima = acima + 1
    print("Média:", round(media, 2))
    print("Acima da média:", acima)
else:
    print("Nada informado.")
