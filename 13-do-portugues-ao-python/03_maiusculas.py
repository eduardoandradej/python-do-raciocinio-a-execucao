# Módulo 13 — Maiúsculas e minúsculas
#     python3 13-do-portugues-ao-python/03_maiusculas.py
#
# Para o Python, "Sim", "sim" e "SIM" são textos DIFERENTES.
# Também os nomes de variáveis: Nota e nota são duas variáveis distintas.

resposta = "  Sim "                           # como alguém poderia digitar

print(resposta == "sim")                      # False
print(resposta.strip().lower() == "sim")      # True: tira espaços e põe em minúsculas

print("unidade alfa".upper())                 # UNIDADE ALFA
print("UNIDADE ALFA".lower())                 # unidade alfa
print("unidade alfa".title())                 # Unidade Alfa

# Palavras reservadas também: True e False com inicial maiúscula.
# true (minúsculo) gera NameError.
