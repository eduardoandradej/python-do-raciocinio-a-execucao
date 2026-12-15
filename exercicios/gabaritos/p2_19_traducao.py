# Gabarito P2-19 — Tradução de português estruturado para Python
#     python3 exercicios/gabaritos/p2_19_traducao.py
#
#   horas = []                                   horas = []
#   valor = ler()                                valor = int(input(...))
#   enquanto valor <> 0 faça                     while valor != 0:
#       horas.adicionar(valor)                       horas.append(valor)
#       valor = ler()                                valor = int(input(...))
#   fim-enquanto
#   se tamanho(horas) > 0 então                  if len(horas) > 0:
#       media = soma(horas) / tamanho(horas)         media = sum(horas) / len(horas)
#       acima = 0                                    acima = 0
#       para h em horas faça                         for h in horas:
#           se h > media então                           if h > media:
#               acima = acima + 1                            acima = acima + 1
#       escrever(media, acima)                       print(...)
#   senão                                        else:
#       escrever("Nada informado")                   print("Nada informado.")

horas = []
valor = int(input("Horas (0 para encerrar): "))
while valor != 0:
    horas.append(valor)
    valor = int(input("Horas (0 para encerrar): "))

if len(horas) > 0:
    media = sum(horas) / len(horas)
    acima = 0
    for h in horas:
        if h > media:
            acima = acima + 1
    print("Média:", round(media, 2))
    print("Acima da média:", acima)
else:
    print("Nada informado.")
