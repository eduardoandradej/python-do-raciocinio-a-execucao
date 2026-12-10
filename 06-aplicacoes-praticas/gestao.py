# Módulo 06 — Aplicação: Gestão (PROGRAMA PRINCIPAL AO VIVO nº 2)
# Problema: calcular demandas pendentes e classificar o volume de trabalho.
# Novidades: input() lê o que é digitado (sempre como TEXTO) e int() converte para número.

texto_recebidas = input("Demandas recebidas no período: ").strip()
texto_concluidas = input("Demandas concluídas no período: ").strip()

# isdigit() verifica se o texto contém apenas dígitos (0 a 9)
if not (texto_recebidas.isdigit() and texto_concluidas.isdigit()):
    print("Entrada inválida: digite apenas números inteiros, sem letras ou sinais.")
else:
    recebidas = int(texto_recebidas)
    concluidas = int(texto_concluidas)

    if recebidas == 0:
        print("Nenhuma demanda recebida no período.")
    elif concluidas > recebidas:
        print("Inconsistência: há mais demandas concluídas do que recebidas. Revise os dados.")
    else:
        pendentes = recebidas - concluidas
        percentual = concluidas / recebidas * 100

        print("Pendentes:", pendentes)
        print("Concluído:", round(percentual, 1), "%")

        if pendentes == 0:
            print("Volume de trabalho: sem pendências.")
        elif pendentes <= 5:
            print("Volume de trabalho: baixo.")
        elif pendentes <= 15:
            print("Volume de trabalho: moderado.")
        else:
            print("Volume de trabalho: elevado. Avaliar priorização com a equipe.")
