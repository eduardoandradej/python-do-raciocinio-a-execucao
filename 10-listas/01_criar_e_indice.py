# Módulo 10 — Lista: vários valores numa variável
#     python3 10-listas/01_criar_e_indice.py
#
# Uma lista fica entre colchetes [ ] e seus valores são separados por vírgula.
# Cada valor tem uma POSIÇÃO, o ÍNDICE, que começa em 0.

unidades = ["Alfa", "Bravo", "Charlie", "Delta"]     # nomes fictícios

print(unidades)
print(unidades[0])      # primeiro -> Alfa
print(unidades[2])      # terceiro -> Charlie
print(unidades[-1])     # último   -> Delta (índice negativo conta do fim)

# Alterar um valor: basta atribuir na posição
unidades[1] = "Bravo-2"
print(unidades)

# Uma lista de números
pendencias_por_dia = [4, 7, 2, 9, 5]
print("Pendências no 4º dia:", pendencias_por_dia[3])
