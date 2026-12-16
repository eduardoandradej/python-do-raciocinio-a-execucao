# Respostas das previsões e soluções das construções da trilha (Caso Lago Feio).
# Usado para gerar colab/GABARITO.md e para o teste automático (validar_notebooks.py --respostas).
# Formato: caminho -> lista, na ordem do notebook, de ("P", resposta) ou ("C", solução, comentário)
B = "colab/"
G = {
    B + "00_a_historia_comeca.ipynb": [("P", "2")],
    B + "01_a_ocorrencia.ipynb": [
        ("P", "int"), ("P", "str"), ("P", "30"),
        ("C", '''campos_preenchidos = 9
campos_obrigatorios = 12
resultado = round(campos_preenchidos / campos_obrigatorios * 100, 1)
print(resultado)''', "9 / 12 = 0,75; vezes 100 = 75,0."),
    ],
    B + "02_as_primeiras_providencias.ipynb": [
        ("P", "Requisições pendentes"), ("P", "Prazo próximo do fim."),
        ("C", '''exame_realizado = True
laudo_emitido = False
if laudo_emitido:
    resultado = "concluída"
elif exame_realizado:
    resultado = "em andamento"
else:
    resultado = "aguardando"
print(resultado)''', "A ordem importa: primeiro o caso mais completo."),
    ],
    B + "03_o_atendimento_ao_local.ipynb": [
        ("P", "5"), ("P", "12"),
        ("C", '''horas_exames = [2, 3, 1, 4, 2]
total = 0
for h in horas_exames:
    total = total + h
resultado = total
print(resultado)''', "Acumulador começa em 0 antes do for."),
    ],
    B + "04_os_primeiros_registros.ipynb": [
        ("P", "Fragmento de tecido"), ("P", "3"),
        ("C", '''resultado = []
resultado.append("Registro de ocorrência")
resultado.append("Requisição de perícia")
resultado.append("Requisição de exame")
print(resultado)''', "Lista vazia e três append, na ordem."),
    ],
    B + "05_a_linha_do_tempo.ipynb": [
        ("P", "4"), ("P", "2"),
        ("C", '''novos = list(registros)
novos.append(("16:45", "Ponto F"))
novos.append(("07:10", "Ponto G"))
resultado = sorted(novos)
print(resultado)''', "sorted ordena as tuplas pelo horário (HH:MM)."),
    ],
    B + "06_os_desdobramentos.ipynb": [
        ("P", "60"), ("P", "3"), ("P", "3"),
        ("C", '''copia = dict(apreensoes)
copia["veiculos"] = 1
soma = 0
for q in copia.values():
    soma += q
resultado = soma
print(resultado)''', "Com os valores iniciais: 61."),
    ],
    B + "07_flagrantes_e_dados_digitais.ipynb": [
        ("P", "3"), ("P", "1110"),
        ("C", '''copia = list(dados_digitais)
copia.append({"dispositivo": "CEL-004", "mensagens": 150, "imagens": 40, "videos": 5})
m, i, v = 0, 0, 0
for d in copia:
    m += d["mensagens"]
    i += d["imagens"]
    v += d["videos"]
resultado = (m, i, v)
print(resultado)''', "1110 + 150; 290 + 40; 47 + 5."),
    ],
    B + "08_revisando_os_registros.ipynb": [
        ("P", "ValueError"),
        ("C", '''dados_digitais = [{"dispositivo": "CEL-001", "mensagens": 320}, {"dispositivo": "CEL-002", "mensagens": 580}, {"dispositivo": "CEL-003", "mensagens": 210}]
acima = 0
for d in dados_digitais:
    if d["mensagens"] > 300:
        acima = acima + 1
resultado = acima
print(resultado)''', "Tradução linha a linha: para→for, se→if."),
    ],
    B + "09_as_24_horas_da_delegacia.ipynb": [
        ("P", "7"), ("P", "28.6"),
        ("C", '''esperas = [12, 25, 8, 30, 15]
total = 0
for e in esperas:
    total = total + e
resultado = round(total / len(esperas), 1)
print(resultado)''', "90 / 5 = 18,0."),
    ],
    B + "10_do_dado_ao_conhecimento.ipynb": [("P", "3"), ("P", "75.0")],
    B + "11_cada_passo_uma_funcao.ipynb": [
        ("P", "75.0"), ("P", "3"),
        ("C", '''teste = [{"situacao": "concluído"}, {"situacao": "em andamento"}, {"situacao": "concluído"}, {"situacao": "concluído"}]

def percentual_concluido(lista):
    concluidos = contar_por(lista, "situacao").get("concluído", 0)
    return percentual(concluidos, len(lista))

resultado = percentual_concluido(teste)
print(resultado)''', "3 de 4 concluídos: 75,0. A função reaproveita contar_por e percentual, já testadas."),
    ],
}
