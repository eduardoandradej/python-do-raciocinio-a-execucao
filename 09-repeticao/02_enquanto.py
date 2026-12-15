# Módulo 09 — enquanto (while)
#     python3 09-repeticao/02_enquanto.py
#
# Português estruturado:          Python:
#   contador = 1                    contador = 1
#   enquanto contador <= 5:         while contador <= 5:
#       escrever(contador)              print(contador)
#       contador = contador + 1         contador = contador + 1
#
# As três partes da variável de controle:
#   1. INÍCIO     -> contador = 1             (antes do while)
#   2. CONDIÇÃO   -> contador <= 5            (testada antes de cada volta)
#   3. ATUALIZAÇÃO-> contador = contador + 1  (dentro do bloco)

contador = 1                      # 1. início

while contador <= 5:              # 2. condição
    print(contador)
    contador = contador + 1       # 3. atualização

print("Fim. O contador terminou valendo", contador)
