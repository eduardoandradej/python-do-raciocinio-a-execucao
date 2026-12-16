# Vários parâmetros: a ORDEM dos argumentos importa.
#     python3 14-funcoes/03_varios_parametros.py

def percentual(parte, total):
    return round(parte / total * 100, 1)

print(percentual(9, 12))              # 9 de 12 campos preenchidos
print(percentual(12, 9))              # ordem trocada: o resultado não faz sentido
print(percentual(total=12, parte=9))  # com o nome do parâmetro, a ordem deixa de importar

def minutos(horas, mins):
    return horas * 60 + mins

intervalo = minutos(7, 40) - minutos(6, 10)
print("Intervalo:", intervalo, "minutos")
