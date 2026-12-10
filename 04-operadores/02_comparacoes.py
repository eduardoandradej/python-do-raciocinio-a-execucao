# Módulo 04 — Operadores de comparação
# >  maior | <  menor | >= maior ou igual | <= menor ou igual
# == igual | != diferente
# Toda comparação produz um bool: True ou False.

recebidos = 30
processados = 18
pendentes = recebidos - processados

print(pendentes > 10)    # há mais de 10 pendências?
print(pendentes == 0)    # não há pendências?
print(pendentes != 0)    # há alguma pendência?
print(processados >= recebidos)  # tudo foi processado?

prazo_dias = 10
dias_decorridos = 7
dentro_do_prazo = dias_decorridos <= prazo_dias
print("Dentro do prazo?", dentro_do_prazo)

# True e False serão o "combustível" das decisões no próximo módulo.
