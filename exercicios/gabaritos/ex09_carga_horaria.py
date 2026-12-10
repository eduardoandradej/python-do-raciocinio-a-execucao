# Gabarito 9 — Desafio: carga horária com input() (dados fictícios)
#     python3 exercicios/gabaritos/ex09_carga_horaria.py

carga_minima = 40

try:
    horas = int(input("Horas de capacitação concluídas: "))
except ValueError:
    print("Informe um número inteiro.")
else:
    if horas < 0:
        print("Valor inválido.")
    elif horas < carga_minima:
        print("Faltam", carga_minima - horas, "horas.")
    else:
        print("Carga horária mínima atingida.")
