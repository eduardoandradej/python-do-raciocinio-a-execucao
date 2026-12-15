# Respostas das previsões e soluções das construções.
# Usado para (1) gerar os arquivos de gabarito e (2) testar automaticamente os notebooks:
# o validador escreve cada resposta no formulário e cada solução na célula de construção
# e exige o feedback positivo ("Isso mesmo" / "Funcionou").
# Formato: caminho -> lista, na ordem do notebook, de ("P", resposta) ou ("C", solução, comentário)

G = {}

G["colab/00_boas_vindas.ipynb"] = [("P", "6")]
G["colab/01_variaveis_e_operadores.ipynb"] = [
    ("P", "str"), ("P", "2"),
    ("C", '''recebidas = 48
concluidas = 36
resultado = round(concluidas / recebidas * 100, 1)
print(resultado)''', "36 / 48 = 0,75; vezes 100 = 75,0."),
]
G["colab/02_condicionais.ipynb"] = [
    ("P", "Prazo próximo do fim."),
    ("C", '''exame_realizado = True
laudo_emitido = False

if laudo_emitido:
    resultado = "concluída"
elif exame_realizado:
    resultado = "em andamento"
else:
    resultado = "aguardando"
print(resultado)''', "A ordem importa: primeiro o caso mais completo (laudo emitido)."),
]
G["colab/03_repeticao.ipynb"] = [
    ("P", "6"), ("P", "30"),
    ("C", '''horas = [2, 3, 1, 4, 2]
total = 0
for h in horas:
    total = total + h
resultado = total
print(resultado)''', "Acumulador começa em 0 antes do for e soma cada valor."),
]
G["colab/04_listas.ipynb"] = [
    ("P", "RO-102"), ("P", "2"),
    ("C", '''situacoes = ["concluída", "pendente", "pendente", "concluída", "pendente", "em análise"]
contador = 0
for s in situacoes:
    if s == "pendente":
        contador = contador + 1
resultado = contador
print(resultado)''', "Contador soma 1 apenas quando a condição é verdadeira."),
]
G["colab/05_tuplas.ipynb"] = [
    ("P", "tupla"), ("P", "qui"),
    ("C", '''fichas = [("seg", 34), ("ter", 41), ("qua", 29), ("qui", 47), ("sex", 38)]
menor_dia, menor = fichas[0]
for dia, qtd in fichas:
    if qtd < menor:
        menor_dia, menor = dia, qtd
resultado = menor_dia
print(resultado)''', "Mesmo algoritmo do maior, trocando > por <."),
]
G["colab/06_dicionarios.ipynb"] = [
    ("P", "bool"), ("P", "4"),
    ("C", '''exames = ["local", "documentoscopia", "local", "balística", "documentoscopia", "local"]
contagem = {}
for e in exames:
    if e in contagem:
        contagem[e] = contagem[e] + 1
    else:
        contagem[e] = 1
resultado = contagem
print(resultado)''', "Padrão de contagem: chave nova começa em 1; chave existente soma 1."),
]
G["colab/07_estruturas_combinadas.ipynb"] = [
    ("P", "estelionato"),
    ("C", '''bens = [{"lacre": "L-01", "setor": "Depósito 1", "itens": 4},
        {"lacre": "L-02", "setor": "Depósito 2", "itens": 10},
        {"lacre": "L-03", "setor": "Depósito 1", "itens": 6}]
por_setor = {}
for bem in bens:
    por_setor[bem["setor"]] = por_setor.get(bem["setor"], 0) + bem["itens"]
resultado = por_setor
print(resultado)''', "Agrupar = somar o valor na chave da categoria."),
]
G["colab/08_portugues_para_python.ipynb"] = [
    ("P", "ValueError"),
    ("C", '''notas = [8, 6.5, 9, 7, 10]
acima = 0
for nota in notas:
    if nota > 7:
        acima = acima + 1
resultado = acima
print(resultado)''', "Tradução linha a linha: para→for, em→in, se→if."),
]
G["colab/09_aplicacoes_policiais.ipynb"] = [
    ("P", "85.3"),
    ("C", '''esperas = [12, 25, 8, 30, 15]
total = 0
for e in esperas:
    total = total + e
resultado = round(total / len(esperas), 1)
print(resultado)''', "Média = soma / quantidade: 90 / 5 = 18,0."),
]
G["colab/10_dinamica_integradora.ipynb"] = [("P", "7"), ("P", "25.0")]

G["colab/caso-rio-morto/cap00_a_historia_comeca.ipynb"] = [
    ("P", "bool"), ("C", 'resultado = "IP-0062/2026-DFRM"\nprint(resultado, type(resultado))', "Texto entre aspas: str.")]
G["colab/caso-rio-morto/cap01_a_ocorrencia.ipynb"] = [
    ("P", "Requisições pendentes"),
    ("C", '''campos = 12
pericia = True
ml = True
if campos == 12 and pericia and ml:
    resultado = "pronto para encaminhar"
else:
    resultado = "pendente"
print(resultado)''', "and exige todas as condições verdadeiras.")]
G["colab/caso-rio-morto/cap02_as_primeiras_constatacoes.ipynb"] = [
    ("P", "VST-05 aparelho celular"), ("C", "resultado = len(vestigios)\nprint(resultado)", "Depois do append são 6.")]
G["colab/caso-rio-morto/cap03_os_registros_da_investigacao.ipynb"] = [
    ("P", "2"), ("C", "resultado = depoimentos[3][2]\nprint(resultado)", "Quarta tupla (índice 3), terceiro campo (índice 2).")]
G["colab/caso-rio-morto/cap04_processando_informacoes.ipynb"] = [
    ("P", "18"),
    ("C", '''pendentes = 0
for ident, situacao, h in diligencias:
    if situacao == "pendente":
        pendentes = pendentes + 1
resultado = pendentes
print(resultado)''', "DIL-03 e DIL-05.")]
G["colab/caso-rio-morto/cap05_a_dimensao_temporal.ipynb"] = [
    ("P", "4"), ("C", "resultado = registros[2][1]\nprint(resultado)", "Terceiro registro, segundo campo.")]
G["colab/caso-rio-morto/cap06_a_inteligencia_policial.ipynb"] = [
    ("P", "3"),
    ("C", '''contagem = {}
for ident, origem, tipo_doc in documentos:
    contagem[tipo_doc] = contagem.get(tipo_doc, 0) + 1
resultado = contagem
print(resultado)''', "Mesmo padrão de por_origem, agora pela posição 2 da tupla.")]
G["colab/caso-rio-morto/cap07_os_desdobramentos.ipynb"] = [
    ("P", "19"),
    ("C", '''lacres = []
for m in materiais:
    if m["equipe"] == "Equipe 2":
        lacres.append(m["lacre"])
resultado = lacres
print(resultado)''', "Filtrar com if e juntar com append.")]
G["colab/caso-rio-morto/cap08_os_dados_digitais.ipynb"] = [
    ("P", "3"), ("C", "resultado = ordenados[-1][0]\nprint(resultado)", "O último da lista ordenada tem a maior hora.")]
G["colab/caso-rio-morto/cap09_conectando_as_informacoes.ipynb"] = [
    ("P", "3"), ("C", "resultado = sorted(sem_deposito + sem_auto)\nprint(resultado)", "LC-1005 só no auto; LC-1006 só no depósito.")]
G["colab/caso-rio-morto/cap10_do_dado_ao_conhecimento.ipynb"] = [
    ("P", "60.0"),
    ("C", '''em_andamento = []
for l in laudos:
    if l["situacao"] == "em andamento":
        em_andamento.append(l["id"])
resultado = em_andamento
print(resultado)''', "Filtro por situação.")]

G["colab/pratica-integrada/pratica_integrada.ipynb"] = [
    ("P", "int"),
    ("C", '''data_comunicacao = "16/03/2026"
equipes_acionadas = 3
local_preservado = True
resultado = (data_comunicacao, equipes_acionadas, local_preservado)
print(resultado)''', "Cada valor com o tipo adequado: str, int, bool."),
    ("P", "Fragmento de tecido"),
    ("C", '''resultado = []
resultado.append("Registro de ocorrência")
resultado.append("Requisição de perícia")
resultado.append("Requisição de exame")
print(resultado)''', "Lista começa vazia e cresce com append."),
    ("P", "3"),
    ("C", '''situacoes = ["recebido", "recebido", "pendente", "recebido", "pendente", "recebido", "recebido"]
recebidos = 0
pendentes = 0
for s in situacoes:
    if s == "recebido":
        recebidos += 1
    else:
        pendentes += 1
resultado = (recebidos, pendentes)
print(resultado)''', "Dois contadores no mesmo for."),
    ("P", "4"),
    ("C", '''novos = list(registros)
novos.append(("16:45", "Ponto E"))
novos.append(("07:10", "Ponto F"))
resultado = sorted(novos)
print(resultado)''', "sorted ordena as tuplas pelo horário (HH:MM)."),
    ("P", "60"),
    ("C", '''copia = dict(apreensoes)
copia["veiculos"] = 1
total_copia = 0
for q in copia.values():
    total_copia += q
resultado = total_copia
print(resultado)''', "Incluir chave nova e reacumular: 61 com os valores originais."),
    ("P", "3"),
    ("C", '''copia = list(flagrantes)
copia.append({"id": "APF-0034/2026", "documentos_recebidos": 5, "documentos_pendentes": 3})
soma = 0
for f in copia:
    soma += f["documentos_pendentes"]
resultado = soma
print(resultado)''', "0 + 2 + 1 + 3 = 6."),
    ("P", "1110"),
    ("C", '''copia = list(dados_digitais)
copia.append({"dispositivo": "CEL-004", "mensagens": 150, "imagens": 40, "videos": 5})
m, i, v = 0, 0, 0
for d in copia:
    m += d["mensagens"]
    i += d["imagens"]
    v += d["videos"]
resultado = (m, i, v)
print(resultado)''', "1110 + 150; 290 + 40; 47 + 5."),
    ("P", "2"),
    ("C", '''copia = []
for p in procedimentos:
    copia.append(dict(p))
copia[3]["situacao"] = "Formalizado"
contagem_sit = {}
for p in copia:
    contagem_sit[p["situacao"]] = contagem_sit.get(p["situacao"], 0) + 1
resultado = contagem_sit
print(resultado)''', "Alterar um registro muda o indicador: Formalizado 3, Pendente 1."),
]

