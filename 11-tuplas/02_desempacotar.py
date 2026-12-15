# Módulo 11 — Desempacotar uma tupla
#     python3 11-tuplas/02_desempacotar.py
#
# Cada valor da tupla vai para uma variável, na mesma ordem.

registro = ("PR-0042", "2026-12-01", "Unidade Alfa")

protocolo, data, unidade = registro

print("Protocolo:", protocolo)
print("Data:", data)
print("Unidade:", unidade)

# O número de variáveis precisa ser igual ao número de valores.
