# Módulo 04 — Operadores aritméticos
# +  soma | -  subtração | *  multiplicação | /  divisão
# Dados fictícios.
#     python3 04-operadores/01_aritmeticos.py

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

# Tempo médio de atendimento: a divisão "/" sempre gera um float
minutos_totais = 450
atendimentos = 12
print("Tempo médio (min):", minutos_totais / atendimentos)

# Percentual de atividades concluídas (parênteses deixam a ordem explícita)
percentual = (processados / recebidos) * 100
print("Percentual concluído:", round(percentual, 1), "%")

# Atenção: dividir por zero gera erro (ZeroDivisionError).
# No módulo 06 veremos como evitar isso com uma condição.
