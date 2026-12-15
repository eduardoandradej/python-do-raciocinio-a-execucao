# Módulo 09 — Contador e acumulador juntos: média até digitar 0
#     python3 09-repeticao/06_contador_e_acumulador.py
#
# Situação fictícia: tempos de atendimento (em minutos). Digite 0 para encerrar.
# O CONTADOR diz quantos atendimentos; o ACUMULADOR soma os minutos.

quantidade = 0          # contador
soma_minutos = 0        # acumulador

minutos = int(input("Minutos do atendimento (0 para encerrar): "))
while minutos != 0:
    quantidade = quantidade + 1
    soma_minutos = soma_minutos + minutos
    minutos = int(input("Minutos do atendimento (0 para encerrar): "))

if quantidade > 0:
    print("Atendimentos:", quantidade)
    print("Tempo médio:", round(soma_minutos / quantidade, 1), "min")
else:
    print("Nenhum atendimento informado.")    # evita dividir por zero
