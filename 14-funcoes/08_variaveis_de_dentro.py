# As variáveis de dentro ficam dentro: cada função tem o seu próprio espaço de nomes.
#     python3 14-funcoes/08_variaveis_de_dentro.py

def calcular_total(valores):
    total = 0                 # total existe só DENTRO da função
    for v in valores:
        total = total + v
    return total

resultado = calcular_total([3, 4, 5])
print("resultado =", resultado)

total = 100                   # outro total, AQUI FORA: não se mistura com o de dentro
print("calcular_total([1, 1]) =", calcular_total([1, 1]))
print("total aqui fora continua:", total)

# Mudança ao vivo: apague as linhas a partir de "total = 100" e escreva print(total).
# Resultado: NameError: name 'total' is not defined (o total de dentro já não existe).
