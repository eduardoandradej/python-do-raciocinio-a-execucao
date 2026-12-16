# Cada passo do algoritmo, uma função: conferir registros de protocolo (dados fictícios).
#     python3 14-funcoes/09_cada_passo_uma_funcao.py
#
# Algoritmo em português:
#   1. para cada registro, verificar se os campos obrigatórios estão preenchidos
#   2. contar quantos registros estão completos
#   3. calcular o percentual de completos
#   4. escrever o resumo

CAMPOS = ["protocolo", "unidade", "data"]

registros = [
    {"protocolo": "PR-0101", "unidade": "Alfa", "data": "05/10/2026"},
    {"protocolo": "PR-0102", "unidade": "", "data": "05/10/2026"},
    {"protocolo": "PR-0103", "unidade": "Beta", "data": "06/10/2026"},
    {"protocolo": "PR-0104", "unidade": "Beta", "data": ""},
]

def registro_completo(registro):                       # passo 1
    for campo in CAMPOS:
        if registro.get(campo, "") == "":
            return False
    return True

def contar_completos(lista):                           # passo 2
    contador = 0
    for registro in lista:
        if registro_completo(registro):
            contador = contador + 1
    return contador

def percentual(parte, total):                          # passo 3
    if total == 0:
        return 0.0
    return round(parte / total * 100, 1)

def escrever_resumo(lista):                            # passo 4
    completos = contar_completos(lista)
    print("Registros:", len(lista))
    print("Completos:", completos)
    print("Percentual completo:", percentual(completos, len(lista)), "%")
    for registro in lista:
        if not registro_completo(registro):
            print("Conferir:", registro["protocolo"])

escrever_resumo(registros)
