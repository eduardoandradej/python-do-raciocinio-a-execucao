# Módulo 04 — Operadores de comparação
# >  maior | <  menor | >= maior ou igual | <= menor ou igual
# == igual | != diferente
# Toda comparação produz um bool: True ou False.
#     python3 04-operadores/02_comparacoes.py

recebidos = 30
processados = 18
pendentes = recebidos - processados

print("Pendências:", pendentes)
print(pendentes > 10)              # há mais de 10 pendências?
print(pendentes == 0)              # não há nenhuma pendência?
print(pendentes != 0)              # há alguma pendência?
print(processados >= recebidos)    # tudo foi processado?

prazo_dias = 10
dias_decorridos = 7
print("Dentro do prazo?", dias_decorridos <= prazo_dias)

# Experimente: processados = 30. Quais respostas mudam?
