# Módulo 05 — Situação 1: saindo de casa
#     python3 05-logica-e-condicionais/01_saindo_de_casa.py
#
# if = "se" | elif = "senão, se" | else = "senão"
# Os dois-pontos (:) abrem um bloco; o recuo de 4 espaços diz o que está dentro dele.

# --- Parte 1: uma decisão com dois caminhos ---
esta_chovendo = True

if esta_chovendo:
    print("Levar guarda-chuva.")        # executa somente se a condição for True
else:
    print("Sair sem guarda-chuva.")     # executa somente se a condição for False

print("Fechar a porta.")                # fora do bloco: executa sempre

# --- Parte 2: o fluxograma completo, com três caminhos ---
chovendo = True
guarda_chuva = False

if not chovendo:
    print("Sair normalmente")
elif guarda_chuva:
    print("Levar guarda-chuva")
else:
    print("Buscar alternativa")

# Experimente: troque True/False nas variáveis e preveja a saída antes de executar.
