# Módulo 04 — Operadores aritméticos
# +  soma | -  subtração | *  multiplicação | /  divisão
# Dados fictícios.

recebidos = 30
processados = 18

pendentes = recebidos - processados
print("Pendências:", pendentes)

# Saldo de materiais
estoque_inicial = 120
entradas = 40
saidas = 95
saldo = estoque_inicial + entradas - saidas
print("Saldo de materiais:", saldo)

# Multiplicação
equipes = 4
integrantes_por_equipe = 3
print("Total de integrantes:", equipes * integrantes_por_equipe)

# Tempo médio de atendimento (a divisão "/" sempre gera um float)
minutos_totais = 450
atendimentos = 12
tempo_medio = minutos_totais / atendimentos
print("Tempo médio (min):", tempo_medio)

# Percentual de atividades concluídas
percentual = processados / recebidos * 100
print("Percentual concluído:", round(percentual, 1), "%")
