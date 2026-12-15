# Atividade prática integrada ao contexto policial (notebook único + gabarito + dados)
import json
from nb import NB, REPO, COLAB

PASTA = "colab/pratica-integrada/"

AVISO = """
> ⚖️ **História inteiramente fictícia.** Rio Morto, o Vereador X, as unidades, os identificadores e todos os dados foram **inventados** para fins educacionais. Resultados de exames digitais e de inteligência são **conjuntos sintéticos** preparados para a atividade.
> Os programas **organizam, conferem, contam, somam e agrupam**. Não indicam autoria, suspeição ou culpabilidade, não avaliam a validade jurídica de prisões e não substituem análise pericial, investigativa ou jurídica.
"""

# Dados sintéticos (também exportados para dados/dados_ficticios.json)
DADOS = {
    "registro_inicial": {"registro": "RO-0147/2026-DFRM", "municipio": "Rio Morto", "natureza": "Homicídio",
                         "vitimas": 1, "identificacao_confirmada": False, "investigacao_concluida": False},
    "materiais_local": ["Aparelho celular", "Documento", "Fragmento de tecido", "Amostra biológica", "Impressão papilar"],
    "documentos": ["Depoimento", "Relatório", "Depoimento", "Laudo", "Relatório", "Depoimento", "Laudo"],
    "registros_temporais": [["08:00", "Ponto A"], ["09:30", "Ponto B"], ["11:20", "Ponto C"], ["14:10", "Ponto D"]],
    "apreensoes": {"celulares": 8, "computadores": 2, "porcoes": 35, "documentos": 12, "dispositivos": 3},
    "flagrantes": [{"id": "APF-0031/2026", "documentos_recebidos": 8, "documentos_pendentes": 0},
                   {"id": "APF-0032/2026", "documentos_recebidos": 6, "documentos_pendentes": 2},
                   {"id": "APF-0033/2026", "documentos_recebidos": 7, "documentos_pendentes": 1}],
    "dados_digitais": [{"dispositivo": "CEL-001", "mensagens": 320, "imagens": 85, "videos": 12},
                       {"dispositivo": "CEL-002", "mensagens": 580, "imagens": 140, "videos": 28},
                       {"dispositivo": "CEL-003", "mensagens": 210, "imagens": 65, "videos": 7}],
    "redes_sociais": [{"id": "RS-001", "categoria": "Publicação", "documentado": True},
                      {"id": "RS-002", "categoria": "Imagem", "documentado": True},
                      {"id": "RS-003", "categoria": "Vídeo", "documentado": False}],
    "procedimentos": [{"id": "PROC-001", "tipo": "Inquérito", "situacao": "Em andamento"},
                      {"id": "PROC-002", "tipo": "Flagrante", "situacao": "Formalizado"},
                      {"id": "PROC-003", "tipo": "Flagrante", "situacao": "Formalizado"},
                      {"id": "PROC-004", "tipo": "Relatório", "situacao": "Pendente"},
                      {"id": "PROC-005", "tipo": "Exame", "situacao": "Pendente"}],
}

def _py(v, ind=0):
    """Escreve listas/dicionários em Python legível (um registro por linha)."""
    if isinstance(v, list) and v and isinstance(v[0], (dict, list)):
        itens = []
        for x in v:
            itens.append("    " + (repr(tuple(x)) if isinstance(x, list) else _py(x)))
        return "[\n" + ",\n".join(itens) + ",\n]"
    if isinstance(v, dict) and len(repr(v)) > 70:
        return "{\n" + ",\n".join(f"    {k!r}: {x!r}" for k, x in v.items()) + ",\n}"
    return repr(v)

def _q(nome):
    return _py(DADOS[nome]).replace("'", '"')

def _etapa(n, num, titulo, grupos, narrativa, problema):
    n.md(f"""
    ---

    # Etapa {num:02d} · {titulo}

    `👥 {grupos}`

    **🎬 Contexto narrativo.** {narrativa}

    **❓ Problema.** {problema}
    """)

def pratica():
    n = NB("Python: Do Raciocínio à Execução", "Atividade prática integrada ao contexto policial",
           selo="🧩 Atividade prática integrada",
           refs=[("Parte 1", "PARTE_1.md"), ("Parte 2", "PARTE_2.md"), ("Exercícios", "exercicios")])
    n.md(AVISO)
    n.md(f"""
    ## 🗺️ Percurso

    | Etapa | Acontecimento | Fundamento |
    |---|---|---|
    | 01 | Uma ocorrência no início do plantão | variáveis e tipos |
    | 02 | O atendimento ao local e os primeiros registros | listas |
    | 03 | A investigação começa a ganhar volume | repetição, contador, dicionário de contagem |
    | 04 | A participação da inteligência policial | tuplas, desempacotamento, cronologia |
    | 05 | Os desdobramentos da investigação | dicionários, `keys/values/items`, acumulador |
    | 06 | Os registros de prisão em flagrante | listas de dicionários, filtros |
    | 07 | Os dispositivos móveis e os dados digitais | consolidação, booleanos |
    | 08 | A gestão dos procedimentos policiais | agrupamento por situação |
    | 09 | Integrando as informações | dicionários aninhados |
    | 10 | Desafio integrador | todos |

    **Progressão em cada etapa:** acontecimento → dados → problema → estrutura → raciocínio → Python → execução → interpretação.

    **Trabalho em grupo (opcional):** todos trabalham na **mesma** história. Sugestão: Delegacia e plantão (01, 06), Investigação (03, 08), Inteligência (04), Operações (05), Criminalística, Medicina Legal e Papiloscopia (02), Dados digitais (07), Análise de dados e gestão (09, 10). Assuma também perspectivas diferentes da sua carreira. Na etapa 09 os resultados são consolidados.

    > 📌 Execute as etapas **em ordem**: a etapa 09 calcula o resumo a partir dos dados das anteriores. Se reabrir o notebook, use **Ambiente de execução → Executar anteriores**.
    """)
    n.secao("🎬 A história", """
    Numa segunda-feira de manhã, a **Delegacia Fictícia de Rio Morto (DFRM)** recebe a comunicação de que o **Vereador X**, do município fictício de **Rio Morto**, foi encontrado sem vida em uma área rural, com indícios de morte violenta. A autoridade policial de plantão determina as providências iniciais; agentes organizam as informações preliminares; Criminalística, Papiloscopia e Medicina Legal são acionadas.

    Com o passar dos dias, chegam documentos, depoimentos, registros, vestígios, informações digitais e relatórios de inteligência. Novas diligências levam a apreensões e a autos de prisão em flagrante, cuja eventual relação com a morte **permanece objeto de investigação**. O volume cresce e todas as equipes passam a ter a mesma necessidade: **organizar, conferir, processar e interpretar dados**.

    A história **não** termina com a solução do caso. Termina com você sabendo organizar, processar, relacionar e interpretar informações com Python.
    """)

    # ---------------- Etapa 01
    _etapa(n, 1, "Uma ocorrência no início do plantão", "Delegacia e plantão",
           "A delegacia registra a comunicação inicial. Há poucos dados. A identificação formal ainda depende da Papiloscopia.",
           "Como representar essas informações em um programa?")
    n.md("""
    | Campo | Valor |
    |---|---|
    | Registro | RO-0147/2026-DFRM |
    | Município | Rio Morto |
    | Natureza inicial | Homicídio |
    | Quantidade de vítimas | 1 |
    | Identificação formal confirmada | Não |
    | Investigação concluída | Não |
    """)
    n.previsao("Qual é o **tipo** de `vitimas`?", "type(vitimas).__name__", "Número sem casas decimais: int.")
    n.code('''registro = "RO-0147/2026-DFRM"
municipio = "Rio Morto"
natureza = "Homicídio"
vitimas = 1
identificacao_confirmada = False
investigacao_concluida = False

print(registro)
print(municipio)
print(natureza)
print(vitimas)
print(identificacao_confirmada)
print(investigacao_concluida)

print(type(registro))
print(type(municipio))
print(type(natureza))
print(type(vitimas))
print(type(identificacao_confirmada))''')
    n.conferencia()
    n.visual('ver_variaveis("Nome → valor → tipo (cada variável é uma etiqueta para um valor na memória)", registro=registro, municipio=municipio, natureza=natureza, vitimas=vitimas, identificacao_confirmada=identificacao_confirmada, investigacao_concluida=investigacao_concluida)', "Cartões de variáveis")
    n.md("**🧪 Experimentar:** mude os campos e veja o tipo acompanhar o valor.")
    n.code('''#@title 🧪 Atualizar o registro inicial
vitimas = 1 #@param {type:"number"}
identificacao_confirmada = False #@param {type:"boolean"}
natureza = "Homicídio" #@param ["Homicídio", "Morte a esclarecer"]

print("Vítimas:", vitimas, type(vitimas))
print("Identificação confirmada:", identificacao_confirmada, type(identificacao_confirmada))
print("Natureza:", natureza, type(natureza))''')
    n.md("> 💡 Se digitar `1.0` no campo de vítimas, o tipo vira `float`. Quantidade de pessoas é contagem: `int`.")
    n.construir("Acrescente ao registro a **data da comunicação** (`\"16/03/2026\"`), a **quantidade de equipes acionadas** (`3`) e se o **local foi preservado** (`True`). Guarde as três numa tupla `resultado = (data, equipes, local_preservado)`.",
                'data_comunicacao = None      # 🛠️ texto\nequipes_acionadas = None     # 🛠️ inteiro\nlocal_preservado = None      # 🛠️ lógico\nresultado = None             # 🛠️ (data_comunicacao, equipes_acionadas, local_preservado)\nprint(resultado)',
                '("16/03/2026", 3, True)', "Texto entre aspas; número sem aspas; True com T maiúsculo.")

    # ---------------- Etapa 02
    _etapa(n, 2, "O atendimento ao local e os primeiros registros", "Criminalística · Papiloscopia · Medicina Legal",
           "A Criminalística examina o local, a Papiloscopia atua no que é de sua competência e a Medicina Legal recebe a requisição. Materiais são registrados e encaminhados para exames.",
           "Como guardar vários elementos relacionados em **uma única** variável?")
    n.previsao("O que mostra `materiais[2]`?", "materiais[2]", "O índice começa em 0: posição 2 é o terceiro elemento.")
    n.code(f'''materiais = {_q("materiais_local")}

print(materiais)
print(len(materiais))
print(materiais[0])
print(materiais[1])
print(materiais[2])''')
    n.conferencia()
    n.visual('ver_lista(materiais, "materiais", destaque=2)', "Lista como cartões numerados")
    n.code('''materiais.append("Dispositivo de armazenamento")   # inclusão
print(materiais)

for material in materiais:                          # percurso
    print("-", material)''')
    n.md("**🧪 Experimentar:** inclua, altere ou remova um material e acompanhe a lista crescer ou diminuir.")
    n.code('''#@title 🧪 Atualizar a lista de materiais
novo_material = "Chave de veículo" #@param {type:"string"}
posicao_para_alterar = 1 #@param {type:"slider", min:0, max:5}
novo_valor = "Documento de identificação" #@param {type:"string"}
remover_ultimo = False #@param {type:"boolean"}

if novo_material != "" and novo_material not in materiais:
    materiais.append(novo_material)
materiais[posicao_para_alterar] = novo_valor
if remover_ultimo:
    materiais.pop()
print(len(materiais), "materiais:", materiais)''')
    n.visual('ver_lista(materiais, "materiais (atualizada)", destaque=posicao_para_alterar)', "Lista atualizada")
    n.construir("Crie a lista `resultado` com os **documentos administrativos** produzidos no atendimento: `\"Registro de ocorrência\"`, `\"Requisição de perícia\"` e `\"Requisição de exame\"`, nesta ordem, usando `append`.",
                'resultado = []\n# 🛠️ use resultado.append(...) três vezes\n\nprint(resultado)',
                '["Registro de ocorrência", "Requisição de perícia", "Requisição de exame"]', "Comece com a lista vazia e acrescente na ordem pedida.")

    # ---------------- Etapa 03
    _etapa(n, 3, "A investigação começa a ganhar volume", "Investigação",
           "Depoimentos, relatórios e laudos passam a integrar o inquérito IP-0062/2026-DFRM. A autoridade policial pede uma consolidação quantitativa.",
           "Quantos documentos foram recebidos? Quantos de cada categoria?")
    n.code(f'''documentos = {_q("documentos")}

print(len(documentos))
for documento in documentos:
    print(documento)''')
    n.previsao("Quantos **depoimentos**?", "total_depoimentos", "Conte quantas vezes 'Depoimento' aparece.")
    n.code('''total_depoimentos = 0
for documento in documentos:
    if documento == "Depoimento":
        total_depoimentos += 1
print(total_depoimentos)''')
    n.conferencia()
    n.code('''contagem = {}
passos = []
for documento in documentos:
    if documento in contagem:
        contagem[documento] += 1
    else:
        contagem[documento] = 1
    passos.append([len(passos) + 1, documento, str(contagem)])
print(contagem)''')
    n.visual('''ver_passos(["volta", "documento lido", "contagem depois da volta"], passos, "Como o dicionário de contagem é construído")
ver_barras(contagem, "Documentos por categoria", "documentos")''', "Passo a passo e gráfico")
    n.md("**🧪 Experimentar:** acrescente documentos e veja os indicadores mudarem.")
    n.code('''#@title 🧪 Novos documentos recebidos
novo_tipo = "Laudo" #@param ["Depoimento", "Relatório", "Laudo", "Ofício"]
quantidade = 1 #@param {type:"slider", min:0, max:5}

documentos_atualizados = documentos + [novo_tipo] * quantidade
contagem_atualizada = {}
for documento in documentos_atualizados:
    contagem_atualizada[documento] = contagem_atualizada.get(documento, 0) + 1
print(len(documentos_atualizados), "documentos:", contagem_atualizada)''')
    n.construir("Cada documento tem uma situação. Conte quantos estão **recebidos** e quantos **pendentes** e guarde em `resultado = (recebidos, pendentes)`.",
                'situacoes = ["recebido", "recebido", "pendente", "recebido", "pendente", "recebido", "recebido"]\nrecebidos = 0\npendentes = 0\n# 🛠️ percorra situacoes e use if/else\n\nresultado = None   # 🛠️ (recebidos, pendentes)\nprint(resultado)',
                "(5, 2)", "Dois contadores, um if/else dentro do for.")

    # ---------------- Etapa 04
    _etapa(n, 4, "A participação da inteligência policial", "Inteligência",
           "A equipe de inteligência disponibiliza um relatório com **registros temporais previamente documentados**, ligados a pontos **simbólicos** (A, B, C, D) sem correspondência com locais ou pessoas reais.",
           "Como organizar os registros em ordem cronológica, garantindo que cada par horário–local não seja desfeito?")
    n.md("""
    | Horário | Local simbólico |
    |---|---|
    | 08:00 | Ponto A |
    | 09:30 | Ponto B |
    | 11:20 | Ponto C |
    | 14:10 | Ponto D |

    Cada linha é um **registro fixo** (horário e local andam juntos): por isso, **tupla**. O conjunto de registros pode crescer: por isso, **lista de tuplas**.
    """)
    n.previsao("Qual é o valor de `contador` ao final?", "contador", "Uma volta por tupla.")
    n.code('''registros = [
    ("08:00", "Ponto A"),
    ("09:30", "Ponto B"),
    ("11:20", "Ponto C"),
    ("14:10", "Ponto D")
]

contador = 0
for horario, local in registros:
    contador += 1
    print(contador, horario, local)''')
    n.conferencia()
    n.md("""
    ```text
    1 08:00 Ponto A
    2 09:30 Ponto B
    3 11:20 Ponto C
    4 14:10 Ponto D
    ```
    """)
    n.md("**👣 Acompanhe cada volta do `for`:** mova o controle e execute.")
    n.code('''#@title 👣 Volta do for
volta = 1 #@param {type:"slider", min:1, max:4}

horario, local = registros[volta - 1]     # a tupla da volta atual, desempacotada
print("Volta", volta, "| tupla processada:", registros[volta - 1])
print("horario =", horario, "| local =", local, "| contador =", volta)''')
    n.visual('''ver_tabela(["volta", "tupla", "horario", "local", "contador"],
           [[i + 1, registros[i], registros[i][0], registros[i][1], i + 1] for i in range(volta)],
           f"Estado até a volta {volta}", destaque=volta - 1)
coordenadas = {"Ponto A": (1, 1), "Ponto B": (4, 3), "Ponto C": (7, 2), "Ponto D": (9, 5)}
ver_trajeto(registros, coordenadas, f"Esquema fictício dos 4 registros — volta {volta} destacada na tabela (não indica presença de ninguém)")''', "Volta destacada e esquema")
    n.code('''registro = ("08:00", "Ponto A")
registro[0] = "08:15"     # TypeError: tupla não pode ser alterada''', erro=True)
    n.visual('''ver_tabela(["", "lista", "tupla"], [["escrita", "[ ]", "( )"], ["pode mudar?", "sim (append, alterar, remover)", "não (registro fixo)"], ["uso aqui", "o conjunto de registros", "cada par horário–local"]], "Lista × tupla")''')
    n.code('''#@title 🧪 Quantos registros apresentar?
quantos = 3 #@param {type:"slider", min:0, max:4}
contador = 0
for horario, local in registros[:quantos]:
    contador += 1
    print(contador, horario, local)
print("Voltas executadas:", contador)''')
    n.md("> ⚠️ Registros temporais mostram **o que foi documentado**. Não comprovam presença nem autoria.")
    n.construir("Acrescente os registros `(\"16:45\", \"Ponto E\")` e `(\"07:10\", \"Ponto F\")` a uma cópia da lista e guarde em `resultado` a lista **em ordem cronológica** (use `sorted`).",
                'novos = list(registros)\n# 🛠️ novos.append(...) duas vezes\nresultado = None   # 🛠️ sorted(novos)\nprint(resultado)',
                'sorted(registros + [("16:45", "Ponto E"), ("07:10", "Ponto F")])', "sorted() ordena as tuplas pela primeira posição (o horário).")

    # ---------------- Etapa 05
    _etapa(n, 5, "Os desdobramentos da investigação", "Operações",
           "Novas diligências, com mandados expedidos pela Justiça, resultam em apreensões de aparelhos, documentos e porções de substâncias encaminhadas para exame. A delegacia consolida os quantitativos registrados pelas equipes.",
           "Como guardar quantidades **com o nome** de cada categoria e somá-las?")
    n.code(f'''apreensoes = {_q("apreensoes")}

print(apreensoes["celulares"])
print(apreensoes["computadores"])
print(apreensoes.keys())
print(apreensoes.values())
print(apreensoes.items())

for material, quantidade in apreensoes.items():
    print(material, quantidade, type(quantidade))''')
    n.visual('ver_dicionario(apreensoes, "apreensoes")', "Chave → valor")
    n.previsao("Qual é o **total** de unidades contabilizadas?", "total", "8 + 2 + 35 + 12 + 3.")
    n.code('''total = 0
for quantidade in apreensoes.values():
    total += quantidade
print(total)''')
    n.conferencia()
    n.md("> 📏 O total é só a **soma de unidades** de categorias diferentes. Não representa massa de substâncias, valor econômico nem gravidade criminal.")
    n.code('''#@title 🧪 Atualização dos materiais registrados
celulares = 8 #@param {type:"slider", min:0, max:50, step:1}
computadores = 2 #@param {type:"slider", min:0, max:20, step:1}
documentos_apreendidos = 12 #@param {type:"slider", min:0, max:100, step:1}

apreensoes["celulares"] = celulares
apreensoes["computadores"] = computadores
apreensoes["documentos"] = documentos_apreendidos

total = 0
for quantidade in apreensoes.values():
    total += quantidade
print("Total de unidades contabilizadas:", total)''')
    n.visual('''ver_indicadores(apreensoes, "Quantitativos por categoria")
ver_barras(apreensoes, "Apreensões registradas (fictício)", "unidades")''', "Indicadores")
    n.construir("Em uma **cópia** do dicionário, inclua a categoria `\"veiculos\"` com `1` unidade e guarde em `resultado` o novo total.",
                'copia = dict(apreensoes)\n# 🛠️ inclua a chave "veiculos"\n# 🛠️ some os valores com um acumulador\nresultado = None\nprint(resultado)',
                "sum(apreensoes.values()) + 1", "copia['veiculos'] = 1; depois some copia.values().")

    # ---------------- Etapa 06
    _etapa(n, 6, "Os registros de prisão em flagrante", "Delegacia e plantão",
           "Com os desdobramentos, são formalizados autos de prisão em flagrante. O plantão acompanha a **organização administrativa**: alguns documentos chegaram, outros aguardam complementação.",
           "Quais registros têm pendências documentais cadastradas?")
    n.code(f'''flagrantes = {_q("flagrantes")}

for flagrante in flagrantes:
    if flagrante["documentos_pendentes"] > 0:
        print(flagrante["id"], flagrante["documentos_pendentes"])''')
    n.previsao("Qual é o **total** de documentos pendentes?", "total_pendencias", "0 + 2 + 1.")
    n.code('''total_pendencias = 0
for flagrante in flagrantes:
    total_pendencias += flagrante["documentos_pendentes"]
print(total_pendencias)''')
    n.conferencia()
    n.code('''#@title 🔎 Filtro da tabela
filtro = "Todos" #@param ["Todos", "Sem pendências cadastradas", "Com pendências cadastradas"]

selecionados = []
for flagrante in flagrantes:
    if filtro == "Todos":
        selecionados.append(flagrante)
    elif filtro == "Sem pendências cadastradas" and flagrante["documentos_pendentes"] == 0:
        selecionados.append(flagrante)
    elif filtro == "Com pendências cadastradas" and flagrante["documentos_pendentes"] > 0:
        selecionados.append(flagrante)
for f in selecionados:
    print(f["id"], "| recebidos:", f["documentos_recebidos"], "| pendentes:", f["documentos_pendentes"])
print(len(selecionados), "registro(s)")''')
    n.visual('ver_tabela(["id", "documentos recebidos", "documentos pendentes"], [[f["id"], f["documentos_recebidos"], f["documentos_pendentes"]] for f in selecionados], f"Filtro: {filtro}")', "Tabela filtrada")
    n.md("> ⚖️ Ausência de pendência **administrativa** cadastrada não diz nada sobre a **validade jurídica** da prisão, que é avaliada pelas autoridades competentes.")
    n.construir("Acrescente a uma cópia o registro `{\"id\": \"APF-0034/2026\", \"documentos_recebidos\": 5, \"documentos_pendentes\": 3}` e guarde em `resultado` o novo total de pendências.",
                'copia = list(flagrantes)\n# 🛠️ copia.append({...})\n# 🛠️ acumule documentos_pendentes\nresultado = None\nprint(resultado)', "6", "3 + 3.")

    # ---------------- Etapa 07
    _etapa(n, 7, "Os dispositivos móveis e os dados digitais", "Dados digitais · Criminalística",
           "Dispositivos apreendidos passam por **exames autorizados judicialmente**. Os relatórios técnicos chegam com quantitativos estruturados, e informações de redes sociais **já documentadas** são incorporadas. Aqui, tudo é **sintético e previamente preparado**: não há extração, consulta a perfis ou acesso a aparelhos.",
           "Como consolidar os quantitativos dos relatórios?")
    n.previsao("Qual é o total de **mensagens**?", "total_mensagens", "320 + 580 + 210.")
    n.code(f'''dados_digitais = {_q("dados_digitais")}

total_mensagens = 0
total_imagens = 0
total_videos = 0
for dispositivo in dados_digitais:
    total_mensagens += dispositivo["mensagens"]
    total_imagens += dispositivo["imagens"]
    total_videos += dispositivo["videos"]

print("Mensagens:", total_mensagens)
print("Imagens:", total_imagens)
print("Vídeos:", total_videos)''')
    n.conferencia()
    n.visual('''for d in dados_digitais:
    ver_cartao(d["dispositivo"] + " (sintético)", {"mensagens": d["mensagens"], "imagens": d["imagens"], "vídeos": d["videos"]})
ver_indicadores({"mensagens": total_mensagens, "imagens": total_imagens, "vídeos": total_videos}, "Consolidado dos relatórios")
ver_barras({d["dispositivo"]: d["mensagens"] for d in dados_digitais}, "Mensagens por dispositivo", "mensagens")''', "Cartões e indicadores")
    n.code(f'''redes_sociais = {_q("redes_sociais")}

for registro in redes_sociais:
    if registro["documentado"]:
        print(registro["id"], registro["categoria"])''')
    n.md("""
    > 🧠 **Reflexão.** Mais de mil mensagens não significam mais informação relevante. Quantidade é **volume**; relevância depende de **análise profissional e de contexto**. O programa conta; quem interpreta é a equipe.
    """)
    n.construir("Acrescente a uma cópia o dispositivo `{\"dispositivo\": \"CEL-004\", \"mensagens\": 150, \"imagens\": 40, \"videos\": 5}` e guarde em `resultado` a tupla `(mensagens, imagens, videos)` recalculada.",
                'copia = list(dados_digitais)\n# 🛠️ inclua o CEL-004 e acumule os três totais\nresultado = None\nprint(resultado)', "(1260, 330, 52)", "Três acumuladores, como no código acima.")

    # ---------------- Etapa 08
    _etapa(n, 8, "A gestão dos procedimentos policiais", "Investigação · Gestão",
           "Inquérito, flagrantes, relatórios e exames passam a ser acompanhados pela delegacia. Alguns estão concluídos, outros em andamento ou pendentes.",
           "Como acompanhar o andamento administrativo por situação?")
    n.code(f'''procedimentos = {_q("procedimentos")}

for procedimento in procedimentos:
    if procedimento["situacao"] == "Pendente":
        print(procedimento["id"], procedimento["tipo"])''')
    n.previsao("Quantos procedimentos estão **Formalizados**?", 'situacoes["Formalizado"]', "PROC-002 e PROC-003.")
    n.code('''situacoes = {}
for procedimento in procedimentos:
    situacao = procedimento["situacao"]
    if situacao in situacoes:
        situacoes[situacao] += 1
    else:
        situacoes[situacao] = 1
print(situacoes)''')
    n.conferencia()
    n.code('''#@title 🔎 Filtro por situação
filtro = "Pendente" #@param ["Todos", "Em andamento", "Formalizado", "Pendente"]
quantidade = 0
for p in procedimentos:
    if filtro == "Todos" or p["situacao"] == filtro:
        quantidade += 1
        print(p["id"], p["tipo"], "-", p["situacao"])
print("Registros no filtro:", quantidade)''')
    n.visual('''ver_tabela(["id", "tipo", "situação"], [[p["id"], p["tipo"], p["situacao"]] for p in procedimentos if filtro == "Todos" or p["situacao"] == filtro], f"Filtro: {filtro}")
ver_barras(situacoes, "Procedimentos por situação", "procedimentos")''', "Tabela e gráfico")
    n.construir("Em uma cópia, o `PROC-004` passou a **Formalizado**. Recalcule o dicionário de situações e guarde em `resultado`.",
                'copia = []\nfor p in procedimentos:\n    copia.append(dict(p))\n# 🛠️ altere a situação do PROC-004 (índice 3)\n# 🛠️ recalcule a contagem por situação\nresultado = None\nprint(resultado)',
                '{"Em andamento": 1, "Formalizado": 3, "Pendente": 1}', "copia[3]['situacao'] = 'Formalizado'.")

    # ---------------- Etapa 09
    _etapa(n, 9, "Integrando as informações", "Todos os grupos",
           "A autoridade policial reúne as equipes. Cada setor apresenta o que produziu: delegacia, investigação, inteligência, operações, polícia técnico-científica e dados digitais.",
           "Como consolidar tudo em uma única estrutura, **calculando** os números a partir dos dados das etapas anteriores?")
    n.visual('''ver_convergencia(["Delegacia", "Investigação", "Inteligência", "Operações policiais", "Polícia técnico-científica", "Dados digitais"],
                 "Informações integradas", ["Processamento em Python", "Organização · Conferência · Contagem · Agrupamento", "Relatório consolidado", "Interpretação profissional"])''', "Fluxo de integração")
    n.md("Um **dicionário aninhado** é um dicionário cujos valores também são dicionários: um setor → as categorias daquele setor. É a mesma ideia de chave → valor, um nível acima.")
    n.code('''# Os números são CALCULADOS a partir das etapas anteriores (nada digitado à mão)
resumo = {
    "delegacia": {"procedimentos": len(procedimentos), "flagrantes": len(flagrantes)},
    "investigacao": {"depoimentos": contagem["Depoimento"], "relatorios": contagem["Relatório"]},
    "inteligencia": {"registros_temporais": len(registros)},
    "operacoes": {"unidades_apreendidas": total},
    "policia_tecnico_cientifica": {"laudos_recebidos": contagem["Laudo"], "materiais_do_local": len(materiais)},
    "dados_digitais": {"mensagens": total_mensagens, "imagens": total_imagens, "videos": total_videos},
}

for setor, informacoes in resumo.items():
    print("\\nSETOR:", setor)
    for categoria, quantidade in informacoes.items():
        print(" ", categoria, quantidade)''')
    n.md("> 💡 Se você mudou formulários nas etapas anteriores, os números acima refletem essas mudanças. Isso é **coerência**: o indicador nasce dos registros.")
    n.visual('''for setor, info in resumo.items():
    ver_cartao(setor, info)''', "Cartões por setor")

    # ---------------- Etapa 10
    _etapa(n, 10, "Desafio integrador", "Análise de dados e gestão (com todos)",
           "A investigação continua. Chegaram novos documentos e materiais, um procedimento mudou de situação, um novo relatório de inteligência foi recebido, outros dados digitais foram disponibilizados e pendências foram resolvidas.",
           "Atualizar os conjuntos de dados e produzir uma nova consolidação.")
    n.code('''#@title 📂 Novidades da investigação (dados fictícios) { display-mode: "form" }
novos_documentos = ["Relatório", "Depoimento", "Ofício"]
novos_materiais = {"veiculos": 1, "dispositivos": 2}          # somar a apreensoes
novo_registro_temporal = ("16:45", "Ponto E")
novo_dispositivo = {"dispositivo": "CEL-004", "mensagens": 150, "imagens": 40, "videos": 5}
procedimento_atualizado = ("PROC-005", "Concluído")
pendencias_resolvidas = {"APF-0032/2026": 2}                 # documentos que chegaram
print("Novidades carregadas.")''', form=True)
    desafios = [
        ("Acrescente `novos_documentos` à lista `documentos`.", "Percorra `novos_documentos` com `for` e use `append`."),
        ("Some `novos_materiais` ao dicionário `apreensoes` (crie a chave se não existir).", "`apreensoes[k] = apreensoes.get(k, 0) + v` dentro de um `for k, v in ... .items()`."),
        ("Mostre o tipo de cada valor de `novo_dispositivo`.", "`for chave, valor in novo_dispositivo.items(): print(chave, type(valor))`."),
        ("Percorra `registros` (com o novo registro temporal incluído) com `for`, numerando.", "Reaproveite o contador da etapa 04."),
        ("Use `while` para conferir, um a um, os flagrantes até encontrar o primeiro com pendência.", "`i = 0` e `while i < len(flagrantes) and flagrantes[i][\"documentos_pendentes\"] == 0: i += 1`."),
        ("Aplique `pendencias_resolvidas` aos flagrantes (subtraia dos pendentes e some aos recebidos).", "Compare `flagrante[\"id\"]` com as chaves do dicionário."),
        ("Liste os documentos de uma categoria escolhida.", "`for` + `if documento == categoria`."),
        ("Recalcule a contagem de documentos por categoria.", "Dicionário de contagem da etapa 03."),
        ("Recalcule o total de unidades apreendidas.", "Acumulador sobre `apreensoes.values()`."),
        ("Inclua o `novo_dispositivo` e recalcule os totais digitais.", "Três acumuladores da etapa 07."),
        ("Liste os flagrantes que ainda têm pendências.", "`if flagrante[\"documentos_pendentes\"] > 0`."),
        ("Atualize o `PROC-005` e recalcule as situações.", "Procure o id com `for` e troque `situacao`."),
        ("Apresente indicadores: total de documentos, de unidades, de pendências e de procedimentos pendentes.", "Use os resultados dos desafios anteriores."),
        ("Produza um relatório textual consolidado com `print`.", "Uma linha por indicador, com rótulo."),
        ("Interprete: o que os números mostram e o que **não** mostram?", "Separe registros, pendências, hipóteses e lacunas."),
    ]
    tabela = "\n".join(f"| {i} | {d} | <details><summary>pista</summary>{p}</details> |" for i, (d, p) in enumerate(desafios, 1))
    n.md("### 🛠️ Os 15 desafios\n\n| # | Desafio | Pista gradual |\n|---|---|---|\n" + tabela +
         f"\n\n> O **gabarito comentado** está em um notebook separado: [gabarito_pratica_integrada.ipynb]({COLAB}{PASTA}gabarito_pratica_integrada.ipynb). Tente antes de abrir.")

    n.code('''# 🛠️ Desafios 1 a 6: atualizar os dados
# escreva aqui
''')
    n.code('''# 🛠️ Desafios 7 a 12: processar
# escreva aqui
''')
    n.code('''# 🛠️ Desafios 13 e 14: indicadores e relatório
# escreva aqui
''')
    n.md("""
    **🗣️ Desafio 15 · Interpretação (escreva aqui, dando dois cliques):**

    - O que os números **mostram**:
    - O que **não** mostram:
    - Pendências e lacunas:
    - Quem decide a partir daqui:
    """)
    n.code('''#@title ✅ Conferir a nova consolidação (execute depois dos desafios) { display-mode: "form" }
try:
    _ok = [
        ("documentos com 10 itens", len(documentos) == 10),
        ("apreensões com 'veiculos' = 1 e 'dispositivos' = 5", apreensoes.get("veiculos") == 1 and apreensoes.get("dispositivos") == 5),
        ("CEL-004 incluído em dados_digitais", any(d["dispositivo"] == "CEL-004" for d in dados_digitais)),
        ("APF-0032/2026 sem pendências", [f for f in flagrantes if f["id"] == "APF-0032/2026"][0]["documentos_pendentes"] == 0),
        ("PROC-005 concluído", [p for p in procedimentos if p["id"] == "PROC-005"][0]["situacao"] == "Concluído"),
    ]
    for _nome, _r in _ok:
        print("✅" if _r else "⬜", _nome)
except NameError:
    print("Execute as etapas anteriores (Ambiente de execução → Executar anteriores).")''', form=True)

    # ---------------- Encerramento
    n.secao("🔗 Conexão com as próximas disciplinas do MBA", """
    | Fundamento praticado | Aplicação futura |
    |---|---|
    | Variáveis · tipos | representação, modelagem e qualidade dos dados |
    | Listas · tuplas · dicionários | coleções, registros estruturados, dados por campos |
    | Listas de dicionários | conjuntos de registros (como JSON e tabelas) |
    | Condicionais · filtragem | regras e consultas |
    | Repetição | processamento de dados |
    | Contadores · acumuladores · agrupamento | indicadores, agregação, análise descritiva |
    | Conferência | qualidade de dados |
    | Integração | Engenharia de Dados |
    | Gráficos e painéis | Analytics e Business Intelligence |
    | Interpretação | apoio à tomada de decisão (humana) |

    > Regras programadas (`if`, contagens) **não são inteligência artificial**. São a base sobre a qual dados confiáveis são construídos.
    """)
    n.visual('ver_fluxo(["Dados brutos", "Dados estruturados", "Processamento", "Informação", "Conhecimento", "Apoio à decisão"], "Do dado à decisão")', "Do dado à decisão")
    n.md("""
    ---

    **A história é o contexto. O pensamento computacional é o objeto. Python é o instrumento.**

    *Python: Do Raciocínio à Execução* · material complementar, independente e não oficial.
    """)
    return n

def gabarito():
    n = NB("Python: Do Raciocínio à Execução", "Atividade prática integrada · Gabarito comentado",
           selo="🔑 Gabarito", refs=[("Atividade", "colab/pratica-integrada")])
    n.md(AVISO + "\n> Este notebook é **autocontido**: começa com os dados originais e as novidades da etapa 10.")
    d = {k: _q(k) for k in DADOS}
    n.code(f'''# Dados originais das etapas 01 a 08
documentos = {d["documentos"]}
materiais = {d["materiais_local"]}
registros = [("08:00", "Ponto A"), ("09:30", "Ponto B"), ("11:20", "Ponto C"), ("14:10", "Ponto D")]
apreensoes = {d["apreensoes"]}
flagrantes = {d["flagrantes"]}
dados_digitais = {d["dados_digitais"]}
procedimentos = {d["procedimentos"]}

# Novidades da etapa 10
novos_documentos = ["Relatório", "Depoimento", "Ofício"]
novos_materiais = {{"veiculos": 1, "dispositivos": 2}}
novo_registro_temporal = ("16:45", "Ponto E")
novo_dispositivo = {{"dispositivo": "CEL-004", "mensagens": 150, "imagens": 40, "videos": 5}}
procedimento_atualizado = ("PROC-005", "Concluído")
pendencias_resolvidas = {{"APF-0032/2026": 2}}''')
    n.md("### Etapas 01 a 08 · construções\n\n**01.** `resultado = (\"16/03/2026\", 3, True)` — texto, inteiro e lógico. **02.** três `append` sobre a lista vazia. **03.** contadores `recebidos` e `pendentes` com `if/else` → `(5, 2)`. **04.** `sorted(novos)` ordena pelo horário. **05.** `copia[\"veiculos\"] = 1` e acumulador → 61. **06.** 0 + 2 + 1 + 3 = 6. **07.** (1260, 330, 52). **08.** `{\"Em andamento\": 1, \"Formalizado\": 3, \"Pendente\": 1}`.")
    n.md("### Desafios 1 a 6 · atualizar os dados\n\nComentário: atualizar é **acrescentar** (`append`), **somar a uma chave** (`get(k, 0) + v`) ou **trocar um valor** encontrado com `for` + `if`.")
    n.code('''# 1) novos documentos
for doc in novos_documentos:
    documentos.append(doc)
print("1)", len(documentos), "documentos")

# 2) novos materiais (cria a chave se não existir)
for material, qtd in novos_materiais.items():
    apreensoes[material] = apreensoes.get(material, 0) + qtd
print("2)", apreensoes)

# 3) tipos dos valores do novo dispositivo
for chave, valor in novo_dispositivo.items():
    print("3)", chave, type(valor).__name__)

# 4) registros temporais numerados
registros.append(novo_registro_temporal)
contador = 0
for horario, local in registros:
    contador += 1
    print("4)", contador, horario, local)

# 5) while: primeiro flagrante com pendência
i = 0
while i < len(flagrantes) and flagrantes[i]["documentos_pendentes"] == 0:
    print("5) conferido sem pendência:", flagrantes[i]["id"])
    i += 1
if i < len(flagrantes):
    print("5) primeiro com pendência:", flagrantes[i]["id"])

# 6) pendências resolvidas
for flagrante in flagrantes:
    if flagrante["id"] in pendencias_resolvidas:
        chegaram = pendencias_resolvidas[flagrante["id"]]
        flagrante["documentos_pendentes"] -= chegaram
        flagrante["documentos_recebidos"] += chegaram
print("6)", flagrantes)''')
    n.md("### Desafios 7 a 12 · processar\n\nComentário: são os mesmos padrões das etapas, agora sobre dados atualizados. O resultado muda porque os **registros** mudaram, não porque alguém digitou um número novo.")
    n.code('''# 7) documentos de uma categoria
categoria = "Relatório"
for documento in documentos:
    if documento == categoria:
        print("7)", documento)

# 8) contagem por categoria
contagem = {}
for documento in documentos:
    contagem[documento] = contagem.get(documento, 0) + 1
print("8)", contagem)

# 9) total de unidades apreendidas
total = 0
for quantidade in apreensoes.values():
    total += quantidade
print("9)", total)

# 10) dados digitais
dados_digitais.append(novo_dispositivo)
total_mensagens, total_imagens, total_videos = 0, 0, 0
for d in dados_digitais:
    total_mensagens += d["mensagens"]
    total_imagens += d["imagens"]
    total_videos += d["videos"]
print("10)", total_mensagens, total_imagens, total_videos)

# 11) flagrantes ainda com pendência
for flagrante in flagrantes:
    if flagrante["documentos_pendentes"] > 0:
        print("11)", flagrante["id"], flagrante["documentos_pendentes"])

# 12) procedimento atualizado e situações
id_proc, nova_situacao = procedimento_atualizado
for p in procedimentos:
    if p["id"] == id_proc:
        p["situacao"] = nova_situacao
situacoes = {}
for p in procedimentos:
    situacoes[p["situacao"]] = situacoes.get(p["situacao"], 0) + 1
print("12)", situacoes)''')
    n.md("### Desafios 13 e 14 · indicadores e relatório")
    n.code('''pendencias = 0
for f in flagrantes:
    pendencias += f["documentos_pendentes"]

print("=" * 48)
print("RELATÓRIO CONSOLIDADO · IP-0062/2026-DFRM (fictício)")
print("=" * 48)
print("Documentos recebidos:", len(documentos), contagem)
print("Unidades apreendidas (soma de categorias):", total)
print("Registros temporais documentados:", len(registros))
print("Dados digitais:", total_mensagens, "mensagens,", total_imagens, "imagens,", total_videos, "vídeos")
print("Pendências documentais em flagrantes:", pendencias)
print("Procedimentos por situação:", situacoes)
print("Situação geral: investigação em andamento.")''')
    n.visual('ver_indicadores({"documentos": len(documentos), "unidades apreendidas": total, "pendências": pendencias, "procedimentos pendentes": situacoes.get("Pendente", 0)}, "Nova consolidação")', "Indicadores")
    n.md("""
    ### Desafio 15 · interpretação (resposta comentada)

    - **Mostram:** volume e andamento dos registros (10 documentos, 63 unidades apreendidas, 1 pendência documental, 1 procedimento pendente).
    - **Não mostram:** autoria, culpabilidade, relação entre as apreensões e a morte, relevância de mensagens ou de registros temporais.
    - **Lacunas:** o conteúdo dos documentos e laudos; o significado dos dados digitais; o APF-0033/2026 ainda tem pendência; o PROC-004 segue pendente.
    - **Quem decide:** autoridade policial, perícia, Ministério Público e Judiciário, cada um na sua competência. O programa organizou os dados para que essa análise seja feita com mais clareza.
    """)
    return n

def exportar_dados(caminho):
    with open(caminho, "w", encoding="utf-8") as f:
        json.dump(DADOS, f, ensure_ascii=False, indent=2)
        f.write("\n")

NOTEBOOKS_PRATICA = {"pratica_integrada": pratica, "gabarito_pratica_integrada": gabarito}
