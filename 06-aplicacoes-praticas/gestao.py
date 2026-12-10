# Módulo 06 — Gestão: pendências com entrada de dados
# DEMONSTRAÇÃO PRINCIPAL B
#     python3 06-aplicacoes-praticas/gestao.py
#
# Novidades:
#   input()  -> lê o que a pessoa digita; o resultado é sempre TEXTO (str)
#   int()    -> converte o texto para número inteiro
#   try/except ValueError -> se a conversão falhar (ex.: "abc"), mostra uma
#                            mensagem em vez de interromper o programa com erro
# Os limites (0 e 5) são apenas didáticos.

try:
    recebidos = int(input("Demandas recebidas: "))
    concluidos = int(input("Demandas concluídas: "))
except ValueError:
    print("Informe números inteiros.")
else:
    # Coerência: nada negativo e não é possível concluir mais do que foi recebido.
    if not 0 <= concluidos <= recebidos:
        print("Contagens incoerentes.")
    else:
        pendencias = recebidos - concluidos
        print("Pendências:", pendencias)
        if recebidos > 0:
            print("Concluído:", round(concluidos / recebidos * 100, 1), "%")

        if pendencias == 0:
            print("Nenhuma pendência.")
        elif pendencias <= 5:
            print("Até cinco pendências.")
        else:
            print("Mais de cinco pendências.")
