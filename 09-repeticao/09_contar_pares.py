# Módulo 09 — Repetição com decisão: contar os pares
#     python3 09-repeticao/09_contar_pares.py
#
# % é o RESTO da divisão. Um número é par quando o resto da divisão por 2 é 0.

pares = 0                       # contador

for numero in range(1, 21):
    if numero % 2 == 0:
        pares = pares + 1

print("Pares de 1 a 20:", pares)

# Somar de 1 a 100 com for + acumulador:
soma = 0
for numero in range(1, 101):
    soma = soma + numero
print("Soma de 1 a 100:", soma)
