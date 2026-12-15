# Estudo de caso narrativo: Caso Rio Morto (inteiramente fictício)
import textwrap
from nb import NB, REPO, COLAB

PASTA = "colab/caso-rio-morto/"

CAPITULOS = [
    ("cap00_a_historia_comeca", "A história começa", "Variáveis e tipos", "Delegacia e plantão"),
    ("cap01_a_ocorrencia", "A ocorrência", "Condicionais", "Delegacia e plantão"),
    ("cap02_as_primeiras_constatacoes", "As primeiras constatações", "Listas", "Polícia técnico-científica"),
    ("cap03_os_registros_da_investigacao", "Os registros da investigação", "Tuplas", "Investigação"),
    ("cap04_processando_informacoes", "Processando informações", "Repetição: contador e acumulador", "Análise de dados e gestão"),
    ("cap05_a_dimensao_temporal", "A dimensão temporal", "Lista de tuplas em ordem", "Investigação"),
    ("cap06_a_inteligencia_policial", "A inteligência policial", "Dicionários: contar e agrupar", "Inteligência"),
    ("cap07_os_desdobramentos", "Os desdobramentos da investigação", "Lista de dicionários: filtros", "Operações"),
    ("cap08_os_dados_digitais", "Os dados digitais", "Filtrar, contar e ordenar registros", "Polícia técnico-científica"),
    ("cap09_conectando_as_informacoes", "Conectando as informações", "Comparar estruturas: comuns, divergentes, ausentes", "Inteligência"),
    ("cap10_do_dado_ao_conhecimento", "Do dado ao conhecimento", "Indicadores, painel e relatório", "Análise de dados e gestão"),
]

AVISO = """
> ⚖️ **Caso inteiramente fictício.** Rio Morto, o Vereador X, as pessoas, as unidades, os números de procedimento e todos os dados foram **inventados** para fins educacionais. Qualquer semelhança com fatos reais é coincidência.
> Os programas **organizam, conferem, contam e comparam** registros. Eles **não** indicam autoria, suspeição ou culpabilidade e **não** substituem análise pericial, investigativa ou jurídica.
"""

FICHA = """
| Elemento | Dado fictício |
|---|---|
| Município | **Rio Morto** (fictício) |
| Fato | o **Vereador X** foi encontrado sem vida na **Estrada Fictícia da Serra Velha, km 12** |
| Data e hora da comunicação | 14/03/2026, por volta de 23:40 |
| Unidade | **Delegacia Fictícia de Rio Morto (DFRM)** |
| Registro de ocorrência | **RO-0147/2026-DFRM** |
| Inquérito policial | **IP-0062/2026-DFRM** |
| Setores | Plantão · Cartório · Seção de Investigação (SI) · Núcleo de Inteligência (NI) · Criminalística (CRIM) · Medicina Legal (ML) · Papiloscopia (PAP) · Operações (OP) · Gestão (GES) |
"""

def _nav(i):
    partes = [f"[📖 Índice do caso]({COLAB}{PASTA}indice.ipynb)"]
    if i > 0:
        partes.append(f"[← Capítulo {i-1:02d}]({COLAB}{PASTA}{CAPITULOS[i-1][0]}.ipynb)")
    if i < len(CAPITULOS) - 1:
        partes.append(f"[Capítulo {i+1:02d} →]({COLAB}{PASTA}{CAPITULOS[i+1][0]}.ipynb)")
    return " · ".join(partes)

def _cap(i, situacao, pergunta):
    nome, titulo, conceito, grupo = CAPITULOS[i]
    n = NB(f"🕵️ Caso Rio Morto · Capítulo {i:02d}", f"{titulo} — {conceito}", selo="📖 Estudo de caso fictício",
           refs=[("Caso Rio Morto", "colab/caso-rio-morto")])
    n.md(_nav(i) + "\n" + AVISO)
    n.secao("1 · 🎬 Situação narrativa", situacao)
    n.md(f"""
    **2 · 👥 Papel do grupo:** {grupo} · **3 · 🧠 Conceito de Python:** {conceito}

    **4 · ❓ Pergunta do capítulo:** {pergunta}

    > Cada capítulo é **independente**: os dados de que ele precisa estão na célula 📂 abaixo.
    """)
    return n

def _fecho(n, i, fatos, hipoteses, lacunas, conexao):
    n.secao("13 · 🧾 O que os dados mostram e o que não mostram", f"""
    | Registros e fatos documentados | Hipóteses (a verificar) | Lacunas de informação |
    |---|---|---|
    | {fatos} | {hipoteses} | {lacunas} |

    > Conclusões sobre o caso dependem de **avaliação profissional** (autoridade policial, perícia, Ministério Público, Judiciário). O programa só organiza.
    """)
    n.secao("14 · 🔗 Conexão com o mundo dos dados", conexao)
    prox = f"No próximo capítulo: **{CAPITULOS[i+1][1]}**." if i < len(CAPITULOS) - 1 else "Fim do caso. Volte ao índice e compare o caminho percorrido."
    n.secao("15 · ⏭️ Encerramento", f"{prox}\n\n{_nav(i)}")

# ---------------------------------------------------------------- capítulos

def cap00():
    n = _cap(0, """
    Noite de sábado, 14/03/2026. O plantão da **Delegacia Fictícia de Rio Morto** recebe uma comunicação: o **Vereador X**, conhecido no município, foi encontrado sem vida às margens da Estrada Fictícia da Serra Velha, no km 12. A equipe de plantão começa a **registrar** os primeiros dados.
    """, "Como guardar os primeiros dados do registro de forma organizada e com o tipo certo?")
    n.md(FICHA)
    n.secao("5 · 📂 Dados do capítulo")
    n.code('''municipio = "Rio Morto"
unidade = "Delegacia Fictícia de Rio Morto (DFRM)"
registro = "RO-0147/2026-DFRM"
data = "14/03/2026"
hora_comunicacao = "23:40"
km = 12
equipe_plantao = 3
local_preservado = True''')
    n.secao("6 · 🖼️ Representação visual")
    n.visual('ver_variaveis("Primeiros dados do registro", municipio=municipio, registro=registro, km=km, equipe_plantao=equipe_plantao, local_preservado=local_preservado)')
    n.secao("7 · 📝 Algoritmo (português estruturado)", """
    ```text
    registro = "RO-0147/2026-DFRM"
    km = 12
    local_preservado = Verdadeiro
    escreva(registro, km, local_preservado)
    escreva(tipo(km))
    ```
    """)
    n.previsao("Qual é o **tipo** de `local_preservado`?", "type(local_preservado).__name__", "True/False são do tipo bool.")
    n.secao("8 · 💻 Código e 9 · ▶️ Execução")
    n.code('''print(registro, "| km", km, "| local preservado:", local_preservado)
print("tipo de km:", type(km).__name__)
print("tipo de registro:", type(registro).__name__)
print("tipo de local_preservado:", type(local_preservado).__name__)''')
    n.conferencia()
    n.secao("10 · 🧪 Experimentação", "Mude os campos e observe como o tipo acompanha o valor.")
    n.code('''equipe_plantao = 3 #@param {type:"slider", min:1, max:8}
hora_comunicacao = "23:40" #@param {type:"string"}
print("Equipe:", equipe_plantao, "->", type(equipe_plantao).__name__)
print("Hora:", hora_comunicacao, "->", type(hora_comunicacao).__name__, "(hora guardada como texto)")''')
    n.secao("11 · 💬 Explicação", "Cada variável é um **nome** ligado a um **valor**, e o valor tem um **tipo**. Hora entra como texto (`str`) porque não vamos fazer conta com ela; km e equipe são números (`int`).")
    n.secao("12 · 🛠️ Desafio")
    n.construir("Crie a variável `resultado` com o número do inquérito, `\"IP-0062/2026-DFRM\"`, como texto.",
                'resultado = None   # 🛠️ escreva o número do inquérito entre aspas\nprint(resultado, type(resultado))',
                '"IP-0062/2026-DFRM"', "Texto vai entre aspas; confira hífens e barra.")
    _fecho(n, 0, "comunicação às 23:40; local: km 12; local preservado", "ainda não há hipóteses: só o registro inicial", "circunstâncias do fato; horário em que ocorreu",
           "Variáveis com **tipo correto** são a base da **qualidade de dados**: um sistema que guarda número como texto não consegue somar.")
    return n

def cap01():
    n = _cap(1, """
    O registro de ocorrência precisa de **campos mínimos** antes de ser encaminhado. A equipe também verifica se o local foi preservado e se a Perícia e a Medicina Legal já foram **requisitadas**.
    """, "Que encaminhamentos administrativos ainda faltam, a partir das condições registradas?")
    n.secao("5 · 📂 Dados do capítulo")
    n.code('''registro = "RO-0147/2026-DFRM"
local_preservado = True #@param {type:"boolean"}
pericia_requisitada = True #@param {type:"boolean"}
ml_requisitada = False #@param {type:"boolean"}
campos_preenchidos = 9 #@param {type:"slider", min:0, max:12}
campos_obrigatorios = 12''')
    n.secao("6 · 🖼️ Representação visual")
    n.visual('ver_decisao("campos_preenchidos == campos_obrigatorios", campos_preenchidos == campos_obrigatorios, "Registro completo", f"Faltam {campos_obrigatorios - campos_preenchidos} campo(s)")')
    n.secao("7 · 📝 Algoritmo", """
    ```text
    se campos_preenchidos == campos_obrigatorios:
        escreva("Registro completo")
    senão:
        escreva("Faltam", campos_obrigatorios - campos_preenchidos, "campos")
    se não pericia_requisitada ou não ml_requisitada:
        escreva("Requisições pendentes")
    ```
    """)
    n.previsao("Com os valores iniciais (9 campos; ML não requisitada), qual é a **última linha** mostrada?", "ultima", "Basta uma requisição faltar para o 'ou' dar Verdadeiro.")
    n.secao("8 · 💻 Código e 9 · ▶️ Execução")
    n.code('''if campos_preenchidos == campos_obrigatorios:
    print("Registro completo")
else:
    print("Faltam", campos_obrigatorios - campos_preenchidos, "campos")

if not local_preservado:
    print("Anotar: local não preservado (registrar a circunstância)")

if not pericia_requisitada or not ml_requisitada:
    ultima = "Requisições pendentes"
else:
    ultima = "Requisições enviadas"
print(ultima)''')
    n.conferencia()
    n.secao("10 · 🧪 Experimentação", "Volte à célula 📂, marque `ml_requisitada`, leve os campos a 12 e execute as duas células de novo.")
    n.secao("11 · 💬 Explicação", "`if/else` escolhe um caminho; `not` inverte; `or` é Verdadeiro se **pelo menos um** lado for. O programa aponta **pendências administrativas**; não avalia o fato.")
    n.secao("12 · 🛠️ Desafio")
    n.construir("Com `campos = 12`, `pericia = True` e `ml = True`, guarde em `resultado` o texto `\"pronto para encaminhar\"` se tudo estiver completo, ou `\"pendente\"` caso contrário.",
                'campos = 12\npericia = True\nml = True\nresultado = None   # 🛠️ use if/else com and\nprint(resultado)', '"pronto para encaminhar"', "Todas as condições precisam ser verdadeiras: and.")
    _fecho(n, 1, "requisições à Perícia e à ML; campos do RO", "—", "campos ainda não preenchidos",
           "Regras de validação como estas existem em todo sistema de registro: são **regras de qualidade** aplicadas na entrada dos dados.")
    return n

def cap02():
    n = _cap(2, """
    A **Criminalística** fictícia registra os vestígios coletados no local, cada um com um identificador. A lista ainda está sendo completada.
    """, "Como guardar e atualizar a relação de vestígios, consultando por posição?")
    n.secao("5 · 📂 Dados do capítulo")
    n.code('''vestigios = ["VST-01 estojo de óculos", "VST-02 chave de veículo", "VST-03 marca de pneumático",
             "VST-04 fragmento de papel", "VST-05 aparelho celular"]''')
    n.secao("6 · 🖼️ Representação visual")
    n.visual('ver_lista(vestigios, "vestigios", destaque=4)')
    n.secao("7 · 📝 Algoritmo", """
    ```text
    escreva(tamanho(vestigios))
    escreva(vestigios[0], vestigios[-1])
    vestigios.adicionar("VST-06 papel com anotações")
    ```
    """)
    n.previsao("O que mostra `vestigios[-1]` **antes** do `append`?", "vestigios_antes[-1]", "Índice -1 é o último elemento.")
    n.secao("8 · 💻 Código e 9 · ▶️ Execução")
    n.code('''vestigios_antes = list(vestigios)   # cópia para comparar
print("Total:", len(vestigios))
print("Primeiro:", vestigios[0])
print("Último:", vestigios[-1])

if "VST-06 papel com anotações" not in vestigios:
    vestigios.append("VST-06 papel com anotações")
print("Depois de registrar o VST-06:", len(vestigios), "vestígios")''')
    n.conferencia()
    n.secao("10 · 🧪 Experimentação")
    n.code('''posicao = 2 #@param {type:"slider", min:0, max:5}
print("vestigios[", posicao, "] =", vestigios[posicao])''')
    n.visual('ver_lista(vestigios, "vestigios", destaque=posicao)')
    n.secao("11 · 💬 Explicação", "A lista mantém a **ordem de registro**, aceita inclusões (`append`) e é acessada por **índice**, que começa em 0. O nome do vestígio é só um rótulo: o que ele significa cabe ao laudo pericial.")
    n.secao("12 · 🛠️ Desafio")
    n.construir("Guarde em `resultado` **quantos** vestígios a lista tem agora.", 'resultado = None   # 🛠️ use len()\nprint(resultado)', "len(vestigios)", "len(lista) devolve a quantidade de elementos.")
    _fecho(n, 2, "6 vestígios registrados com identificador", "a relevância de cada vestígio", "resultados dos exames (ainda não há laudos)",
           "Inventários com identificador único são o primeiro passo de **cadeia de custódia** e de qualquer base de dados confiável.")
    return n

def cap03():
    n = _cap(3, """
    A **Seção de Investigação** fictícia formaliza termos de declaração. Cada registro tem **campos fixos**: identificador, data, condição de quem declarou e setor responsável. Não se altera um termo já assinado: corrige-se com um novo termo.
    """, "Por que um registro formal combina com tupla e não com lista?")
    n.secao("5 · 📂 Dados do capítulo")
    n.code('''depoimentos = [
    ("DEP-01", "15/03/2026", "T-01 testemunha", "SI"),
    ("DEP-02", "15/03/2026", "T-02 testemunha", "SI"),
    ("DEP-03", "16/03/2026", "T-03 familiar",   "SI"),
    ("DEP-04", "17/03/2026", "T-04 assessor",   "SI"),
]''')
    n.secao("6 · 🖼️ Representação visual")
    n.visual('ver_tupla(depoimentos[0], ["identificador", "data", "condição", "setor"], "depoimentos[0]")')
    n.secao("7 · 📝 Algoritmo", """
    ```text
    para ident, data, condicao, setor em depoimentos:
        escreva(ident, data, condicao)
    ```
    """)
    n.previsao("Quantos termos foram registrados em `15/03/2026`?", "em_15", "Conte as tuplas cuja posição 1 é '15/03/2026'.")
    n.secao("8 · 💻 Código e 9 · ▶️ Execução")
    n.code('''em_15 = 0
for ident, data, condicao, setor in depoimentos:
    print(ident, "|", data, "|", condicao)
    if data == "15/03/2026":
        em_15 = em_15 + 1
print("Termos em 15/03:", em_15)''')
    n.conferencia()
    n.secao("10 · 🧪 Experimentação", "A célula abaixo tenta **alterar** uma tupla. Execute e leia a última linha do erro.")
    n.code('''depoimentos[0][1] = "16/03/2026"   # TypeError: tupla não aceita alteração''', erro=True)
    n.secao("11 · 💬 Explicação", "A tupla protege o registro contra alteração acidental: é a versão em Python de um **termo formalizado**. A lista de tuplas continua podendo receber novos termos.")
    n.secao("12 · 🛠️ Desafio")
    n.construir("Guarde em `resultado` a **condição** de quem declarou no `DEP-04` (posição 2 da tupla).", 'resultado = None   # 🛠️ depoimentos[3][2]\nprint(resultado)', '"T-04 assessor"', "Quarta tupla: índice 3; terceiro campo: índice 2.")
    _fecho(n, 3, "4 termos de declaração formalizados", "o que cada declaração contribui", "o conteúdo das declarações (não reproduzido aqui)",
           "Registros imutáveis são a base de **trilhas de auditoria** e de bases confiáveis: corrige-se acrescentando, não apagando.")
    return n

def cap04():
    n = _cap(4, """
    A **Gestão** precisa acompanhar o andamento das diligências do inquérito: quantas foram cumpridas, quantas estão pendentes e quantas horas de equipe foram empregadas.
    """, "Como percorrer todas as diligências contando e acumulando?")
    n.secao("5 · 📂 Dados do capítulo")
    n.code('''diligencias = [
    ("DIL-01", "cumprida", 4), ("DIL-02", "cumprida", 6), ("DIL-03", "pendente", 0),
    ("DIL-04", "cumprida", 3), ("DIL-05", "pendente", 0), ("DIL-06", "cumprida", 5),
]   # (identificador, situação, horas de equipe)''')
    n.secao("6 · 🖼️ Representação visual")
    n.visual('ver_tabela(["identificador", "situação", "horas"], [list(d) for d in diligencias], "Diligências do IP-0062/2026-DFRM")')
    n.secao("7 · 📝 Algoritmo", """
    ```text
    cumpridas = 0
    horas = 0
    para ident, situacao, h em diligencias:
        se situacao == "cumprida":
            cumpridas = cumpridas + 1
        horas = horas + h
    ```
    """)
    n.previsao("Quantas **horas** de equipe no total?", "horas", "O acumulador soma o terceiro campo de cada tupla.")
    n.secao("8 · 💻 Código e 9 · ▶️ Execução")
    n.code('''cumpridas = 0
horas = 0
passos = []
for ident, situacao, h in diligencias:
    if situacao == "cumprida":
        cumpridas = cumpridas + 1
    horas = horas + h
    passos.append([ident, situacao, h, cumpridas, horas])

print("Cumpridas:", cumpridas, "de", len(diligencias))
print("Horas de equipe:", horas)''')
    n.visual('ver_passos(["volta", "situação", "h", "cumpridas", "horas"], passos)', "Teste de mesa")
    n.conferencia()
    n.secao("10 · 🧪 Experimentação")
    n.code('''meta_percentual = 80 #@param {type:"slider", min:50, max:100, step:5}
percentual = round(cumpridas / len(diligencias) * 100, 1)
print("Cumpridas:", percentual, "% | meta:", meta_percentual, "%")
if percentual >= meta_percentual:
    print("Meta administrativa atingida")
else:
    print("Abaixo da meta: revisar distribuição das diligências")''')
    n.secao("11 · 💬 Explicação", "**Contador** soma 1 a cada caso que atende à condição; **acumulador** soma um valor. Os dois começam em zero **antes** do `for`.")
    n.secao("12 · 🛠️ Desafio")
    n.construir("Guarde em `resultado` a quantidade de diligências **pendentes**.", 'resultado = None   # 🛠️ contador com for + if\nprint(resultado)', "2", "Compare a situação com 'pendente'.")
    _fecho(n, 4, "4 diligências cumpridas, 2 pendentes, 18 horas", "—", "resultado das diligências pendentes",
           "Contagens e somas são as **métricas** de qualquer painel de gestão (BI).")
    return n

def cap05():
    n = _cap(5, """
    Para reconstruir a **dimensão temporal** do dia, a equipe usa a **agenda pública** do Vereador X (fictícia, divulgada pela Câmara Municipal de Rio Morto) e o registro do horário de cada compromisso. Os locais são identificados apenas como Ponto A, B, C e D.

    > Fonte fictícia e **pública**. Não envolve monitoramento de pessoas nem dados de localização de aparelhos.
    """, "Como percorrer os registros em ordem e numerá-los?")
    n.secao("5 · 📂 Dados do capítulo")
    n.code('''registros = [
    ("08:00", "Ponto A"),
    ("09:30", "Ponto B"),
    ("11:20", "Ponto C"),
    ("14:10", "Ponto D")
]''')
    n.secao("6 · 🖼️ Representação visual")
    n.visual('''coordenadas = {"Ponto A": (1, 1), "Ponto B": (4, 3), "Ponto C": (7, 2), "Ponto D": (9, 5)}
ver_trajeto(registros, coordenadas, "Agenda pública fictícia: sequência dos compromissos (mapa simbólico)")''', "Sequência simbólica")
    n.secao("7 · 📝 Algoritmo", """
    ```text
    contador = 0
    para horario, local em registros:
        contador = contador + 1
        escreva(contador, horario, local)
    ```
    """)
    n.previsao("Qual é o valor de `contador` ao final?", "contador", "Uma volta por registro: 4 registros, 4 voltas.")
    n.secao("8 · 💻 Código e 9 · ▶️ Execução")
    n.code('''contador = 0
for horario, local in registros:
    contador += 1
    print(contador, horario, local)''')
    n.conferencia()
    n.md("""
    > 💡 `contador += 1` é a forma curta de `contador = contador + 1`. A cada volta, o `for` **desempacota** a tupla em `horario` e `local`.
    """)
    n.secao("10 · 🧪 Experimentação", "Inclua o horário do último compromisso conhecido e veja a lista crescer.")
    n.code('''novo_horario = "19:00" #@param {type:"string"}
novo_local = "Ponto E" #@param ["Ponto E", "Ponto A"]
agenda = registros + [(novo_horario, novo_local)]
for i in range(len(agenda)):
    print(i + 1, agenda[i][0], agenda[i][1])
print("Último registro conhecido:", agenda[-1][0])''')
    n.visual('ver_linha_do_tempo([(h, l, "agenda pública") for h, l in agenda] + [("23:40", "comunicação ao plantão", "RO")], "Linha do tempo do dia 14/03 (fictícia)")', "Linha do tempo")
    n.secao("11 · 💬 Explicação", "A linha do tempo mostra **o que está registrado**. O intervalo entre o último compromisso e a comunicação é uma **lacuna**: os dados não dizem o que aconteceu nele.")
    n.secao("12 · 🛠️ Desafio")
    n.construir("Guarde em `resultado` o **local** do terceiro registro de `registros`.", 'resultado = None   # 🛠️ registros[2][1]\nprint(resultado)', '"Ponto C"', "Terceiro registro: índice 2; local: índice 1.")
    _fecho(n, 5, "compromissos públicos às 08:00, 09:30, 11:20, 14:10", "a sequência do restante do dia", "intervalo entre o último registro e as 23:40",
           "Ordenar eventos no tempo é a base da **análise temporal** e das linhas do tempo em ferramentas de análise.")
    return n

def cap06():
    n = _cap(6, """
    O **Núcleo de Inteligência** fictício organiza os **documentos recebidos** pelo inquérito por **origem** e por **tipo**, para saber o que já chegou e de onde.
    """, "Como contar e agrupar documentos usando dicionários?")
    n.secao("5 · 📂 Dados do capítulo")
    n.code('''documentos = [
    ("DOC-01", "Câmara Municipal", "ofício"), ("DOC-02", "CRIM", "laudo"), ("DOC-03", "ML", "laudo"),
    ("DOC-04", "Câmara Municipal", "agenda pública"), ("DOC-05", "SI", "relatório"), ("DOC-06", "PAP", "laudo"),
    ("DOC-07", "SI", "relatório"), ("DOC-08", "Câmara Municipal", "ofício"),
]   # (identificador, origem, tipo)''')
    n.secao("6 · 🖼️ Representação visual")
    n.visual('ver_tabela(["id", "origem", "tipo"], [list(d) for d in documentos], "Documentos recebidos (fictícios)")')
    n.secao("7 · 📝 Algoritmo", """
    ```text
    por_origem = {}
    para ident, origem, tipo_doc em documentos:
        se origem em por_origem:
            por_origem[origem] = por_origem[origem] + 1
        senão:
            por_origem[origem] = 1
    ```
    """)
    n.previsao("Quantos documentos vieram da `\"Câmara Municipal\"`?", 'por_origem["Câmara Municipal"]', "DOC-01, DOC-04 e DOC-08.")
    n.secao("8 · 💻 Código e 9 · ▶️ Execução")
    n.code('''por_origem = {}
por_tipo = {}
for ident, origem, tipo_doc in documentos:
    if origem in por_origem:
        por_origem[origem] = por_origem[origem] + 1
    else:
        por_origem[origem] = 1
    por_tipo[tipo_doc] = por_tipo.get(tipo_doc, 0) + 1

print("Por origem:", por_origem)
print("Por tipo:", por_tipo)''')
    n.visual('ver_barras(por_origem, "Documentos por origem", "documentos")', "Gráfico")
    n.conferencia()
    n.secao("10 · 🧪 Experimentação")
    n.code('''tipo_escolhido = "laudo" #@param ["laudo", "ofício", "relatório", "agenda pública"]
for ident, origem, tipo_doc in documentos:
    if tipo_doc == tipo_escolhido:
        print(ident, "-", origem)''')
    n.secao("11 · 💬 Explicação", "O dicionário liga **categoria → contagem**. O padrão `get(chave, 0) + 1` faz o mesmo que o `if/else` em uma linha. Inteligência aqui é **organização da informação**, não conclusão.")
    n.secao("12 · 🛠️ Desafio")
    n.construir("Guarde em `resultado` o dicionário com a quantidade de documentos por tipo.", 'resultado = None   # 🛠️ pode reaproveitar por_tipo ou recontar\nprint(resultado)',
                '{"ofício": 2, "laudo": 3, "agenda pública": 1, "relatório": 2}', "Chave = tipo; valor = contagem.")
    _fecho(n, 6, "8 documentos recebidos, de 5 origens", "quais documentos serão relevantes", "laudos ainda não recebidos",
           "Agrupar e contar por categoria é o *group by* de SQL e dos painéis de **BI**.")
    return n

def cap07():
    n = _cap(7, """
    O inquérito avança. A equipe de **Operações** fictícia consolida os **quantitativos administrativos** da **Operação Serra Velha** (cumprimento de mandados de busca expedidos pela Justiça) e os autos lavrados (APF-0031/2026 e APF-0032/2026), além dos materiais arrecadados.

    > Apenas dados **administrativos** consolidados após a operação. Nada sobre planejamento tático.
    """, "Como filtrar e somar registros guardados como lista de dicionários?")
    n.secao("5 · 📂 Dados do capítulo")
    n.code('''materiais = [
    {"id": "M-01", "equipe": "Equipe 1", "tipo": "documentos",      "itens": 12, "lacre": "LC-1001"},
    {"id": "M-02", "equipe": "Equipe 1", "tipo": "mídia digital",   "itens": 2,  "lacre": "LC-1002"},
    {"id": "M-03", "equipe": "Equipe 2", "tipo": "documentos",      "itens": 7,  "lacre": "LC-1003"},
    {"id": "M-04", "equipe": "Equipe 2", "tipo": "aparelho celular", "itens": 1, "lacre": "LC-1004"},
    {"id": "M-05", "equipe": "Equipe 3", "tipo": "veículo",          "itens": 1, "lacre": "LC-1005"},
]
autos = ["APF-0031/2026", "APF-0032/2026"]''')
    n.secao("6 · 🖼️ Representação visual")
    n.visual('ver_dicionario(materiais[1], "materiais[1]")')
    n.secao("7 · 📝 Algoritmo", """
    ```text
    total = 0
    para m em materiais:
        se m["tipo"] == "documentos":
            total = total + m["itens"]
    ```
    """)
    n.previsao("Quantos **itens** do tipo `documentos` no total?", "total_docs", "12 + 7.")
    n.secao("8 · 💻 Código e 9 · ▶️ Execução")
    n.code('''total_docs = 0
por_equipe = {}
for m in materiais:
    if m["tipo"] == "documentos":
        total_docs = total_docs + m["itens"]
    por_equipe[m["equipe"]] = por_equipe.get(m["equipe"], 0) + m["itens"]

print("Itens de documentos:", total_docs)
print("Itens por equipe:", por_equipe)
print("Autos lavrados:", len(autos))''')
    n.visual('ver_barras(por_equipe, "Itens arrecadados por equipe (Operação Serra Velha, fictícia)", "itens")', "Gráfico")
    n.conferencia()
    n.secao("10 · 🧪 Experimentação")
    n.code('''minimo = 2 #@param {type:"slider", min:1, max:12}
for m in materiais:
    if m["itens"] >= minimo:
        print(m["id"], m["tipo"], m["itens"], "itens | lacre", m["lacre"])''')
    n.secao("11 · 💬 Explicação", "Cada material é um **dicionário** (campos com nome); o conjunto é uma **lista**. Filtrar = `for` + `if`; consolidar = acumular por chave.")
    n.secao("12 · 🛠️ Desafio")
    n.construir("Guarde em `resultado` a **lista dos lacres** dos materiais da `Equipe 2`.", 'resultado = None   # 🛠️ comece com [] e use append\nprint(resultado)', '["LC-1003", "LC-1004"]', "Filtre por m['equipe'] e adicione m['lacre'].")
    _fecho(n, 7, "5 materiais lacrados; 2 autos lavrados", "a relação de cada material com o fato", "análise dos materiais (depende de exame)",
           "Lista de dicionários é o formato **JSON** que sistemas trocam entre si; consolidar é a etapa de **ETL** da engenharia de dados.")
    return n

def cap08():
    n = _cap(8, """
    Com **autorização judicial** (fictícia), a Criminalística examinou o aparelho **DSP-01** (lacre LC-1004) e entregou, no laudo **LAU-CRIM-07/2026**, uma **tabela sintética** de eventos de comunicação do dia 14/03. Os contatos aparecem só como códigos.

    > Os dados abaixo **já foram produzidos pelo laudo**. Este capítulo não ensina extração, acesso a aparelhos ou interceptação: só **organiza** uma tabela recebida.
    """, "Como filtrar, contar e ordenar eventos de uma tabela?")
    n.secao("5 · 📂 Dados do capítulo")
    n.code('''eventos = [
    {"hora": "21:05", "tipo": "mensagem enviada",  "contato": "C-07"},
    {"hora": "18:40", "tipo": "chamada recebida",  "contato": "C-02"},
    {"hora": "22:10", "tipo": "chamada recebida",  "contato": "C-07"},
    {"hora": "19:55", "tipo": "mensagem recebida", "contato": "C-11"},
    {"hora": "22:31", "tipo": "chamada efetuada",  "contato": "C-02"},
    {"hora": "20:20", "tipo": "mensagem recebida", "contato": "C-07"},
]''')
    n.secao("6 · 🖼️ Representação visual")
    n.visual('ver_tabela(["hora", "tipo", "contato"], [[e["hora"], e["tipo"], e["contato"]] for e in eventos], "Tabela do laudo (ordem recebida)")')
    n.secao("7 · 📝 Algoritmo", """
    ```text
    por_contato = {}
    para e em eventos:
        por_contato[e["contato"]] = por_contato.obter(e["contato"], 0) + 1
    ordenados = ordenar os pares (hora, tipo, contato)
    ```
    """)
    n.previsao("Quantos eventos com o contato `C-07`?", 'por_contato["C-07"]', "21:05, 22:10 e 20:20.")
    n.secao("8 · 💻 Código e 9 · ▶️ Execução")
    n.code('''por_contato = {}
for e in eventos:
    por_contato[e["contato"]] = por_contato.get(e["contato"], 0) + 1
print("Eventos por contato:", por_contato)

# ordenar: montamos tuplas (hora, tipo, contato); sorted() ordena pela 1ª posição
ordenados = sorted([(e["hora"], e["tipo"], e["contato"]) for e in eventos])
for hora, tipo_ev, contato in ordenados:
    print(hora, "|", tipo_ev, "|", contato)''')
    n.visual('ver_linha_do_tempo([(h, t, c) for h, t, c in ordenados], "Eventos do laudo em ordem cronológica")', "Linha do tempo")
    n.conferencia()
    n.md("> 💡 Horas no formato `HH:MM` com dois dígitos podem ser ordenadas como texto: `\"18:40\" < \"22:31\"`.")
    n.secao("10 · 🧪 Experimentação")
    n.code('''a_partir_de = "21:00" #@param ["18:00", "20:00", "21:00", "22:00"]
for hora, tipo_ev, contato in ordenados:
    if hora >= a_partir_de:
        print(hora, tipo_ev, contato)''')
    n.secao("11 · 💬 Explicação", "Contar por contato mostra **frequência**, não **significado**. Mais eventos com um contato não indicam envolvimento: a interpretação cabe à investigação, com outras fontes.")
    n.secao("12 · 🛠️ Desafio")
    n.construir("Guarde em `resultado` a **hora do último evento** do dia (a maior hora).", 'resultado = None   # 🛠️ ordenados[-1][0] ou max()\nprint(resultado)', '"22:31"', "Último da lista ordenada, primeira posição.")
    _fecho(n, 8, "6 eventos de comunicação listados no laudo", "o conteúdo e o contexto dos contatos", "identificação dos contatos (fora do laudo)",
           "Filtrar, contar e ordenar registros é o núcleo da **análise exploratória de dados**; com volumes grandes, ferramentas de Big Data fazem o mesmo.")
    return n

def cap09():
    n = _cap(9, """
    O **Núcleo de Inteligência** cruza duas relações de materiais da Operação Serra Velha: a do **auto de apreensão** (Operações) e a do **recebimento no depósito** (Gestão). Também compara horários da agenda pública com os eventos do laudo.
    """, "O que é comum, o que diverge e o que falta entre duas fontes?")
    n.secao("5 · 📂 Dados do capítulo")
    n.code('''auto = {"LC-1001": 12, "LC-1002": 2, "LC-1003": 7, "LC-1004": 1, "LC-1005": 1}       # lacre: itens
deposito = {"LC-1001": 12, "LC-1002": 2, "LC-1003": 6, "LC-1004": 1, "LC-1006": 3}   # lacre: itens

agenda_horas = ["08:00", "09:30", "11:20", "14:10", "19:00"]
laudo_horas = ["18:40", "19:55", "20:20", "21:05", "22:10", "22:31"]''')
    n.secao("6 · 🖼️ Representação visual")
    n.visual('''lacres = sorted(set(auto) | set(deposito))
linhas = [[l, auto.get(l, "—"), deposito.get(l, "—")] for l in lacres]
ver_tabela(["lacre", "auto de apreensão", "depósito"], linhas, "As duas relações lado a lado")''')
    n.secao("7 · 📝 Algoritmo", """
    ```text
    para lacre em auto:
        se lacre em deposito:
            se auto[lacre] == deposito[lacre]: escreva("confere")
            senão: escreva("divergência de quantidade")
        senão: escreva("ausente no depósito")
    para lacre em deposito:
        se lacre não em auto: escreva("ausente no auto")
    ```
    """)
    n.previsao("Quantos lacres **conferem** (presentes nas duas fontes com a mesma quantidade)?", "len(conferem)", "LC-1001, LC-1002 e LC-1004.")
    n.secao("8 · 💻 Código e 9 · ▶️ Execução")
    n.code('''conferem, divergentes, sem_deposito, sem_auto = [], [], [], []
for lacre in auto:
    if lacre in deposito:
        if auto[lacre] == deposito[lacre]:
            conferem.append(lacre)
        else:
            divergentes.append(lacre)
    else:
        sem_deposito.append(lacre)
for lacre in deposito:
    if lacre not in auto:
        sem_auto.append(lacre)

print("Conferem:", conferem)
print("Divergência de quantidade:", divergentes)
print("No auto, mas não no depósito:", sem_deposito)
print("No depósito, mas não no auto:", sem_auto)''')
    n.visual('ver_barras({"conferem": len(conferem), "divergentes": len(divergentes), "só no auto": len(sem_deposito), "só no depósito": len(sem_auto)}, "Resultado da conferência", "lacres")', "Gráfico")
    n.conferencia()
    n.secao("10 · 🧪 Experimentação: coincidências de horário", """
    Procuramos horas que aparecem **nas duas** fontes (agenda pública e laudo). Uma coincidência é apenas um **ponto para revisão humana**.
    """)
    n.code('''hora_extra = "19:00" #@param ["19:00", "20:20", "23:00"]
laudo = laudo_horas + [hora_extra]
for h in agenda_horas:
    if h in laudo:
        print(h, "-> aparece nas duas fontes: marcar para revisão humana")
print("Fim da comparação.")''')
    n.md("""
    > ⚠️ **Coincidência entre registros não comprova autoria, presença ou culpabilidade.** Ela indica só que dois registros têm um valor igual. Pode ser acaso, erro de registro ou ter explicação simples.
    """)
    n.secao("11 · 💬 Explicação", "Comparar fontes gera **perguntas de qualidade de dados** (por que LC-1003 tem 7 no auto e 6 no depósito? de onde veio LC-1006?). As respostas vêm de **conferência documental**, não do programa.")
    n.secao("12 · 🛠️ Desafio")
    n.construir("Guarde em `resultado` a lista dos lacres que aparecem **em uma fonte só** (nas duas direções), em ordem alfabética.", 'resultado = None   # 🛠️ junte sem_deposito e sem_auto e use sorted()\nprint(resultado)', '["LC-1005", "LC-1006"]', "sorted(sem_deposito + sem_auto).")
    _fecho(n, 9, "3 lacres conferem; 1 diverge; 2 aparecem em uma fonte só", "explicações para as divergências", "documentos que esclareçam LC-1003, LC-1005 e LC-1006",
           "Cruzar bases (o *join* de bancos de dados) é rotina em análise de dados; sem **cuidado metodológico**, cruzamentos produzem falsas conclusões.")
    return n

def cap10():
    n = _cap(10, """
    Encerrando o ciclo, a **Gestão** e a **Análise de dados** fictícias consolidam o que foi **registrado** ao longo do caso em indicadores, painel e um **relatório de situação** do IP-0062/2026-DFRM.
    """, "Como transformar registros em informação útil para a gestão, sem confundir dado com conclusão?")
    n.secao("5 · 📂 Dados do capítulo")
    n.code('''laudos = [
    {"id": "LAU-CRIM-07/2026", "setor": "CRIM", "situacao": "concluído"},
    {"id": "LAU-CRIM-08/2026", "setor": "CRIM", "situacao": "em andamento"},
    {"id": "LAU-ML-03/2026",   "setor": "ML",   "situacao": "concluído"},
    {"id": "LAU-PAP-02/2026",  "setor": "PAP",  "situacao": "concluído"},
    {"id": "LAU-PAP-03/2026",  "setor": "PAP",  "situacao": "em andamento"},
]
diligencias = {"cumpridas": 4, "pendentes": 2}
depoimentos = 4
documentos = 8
pendencias_conferencia = 3   # do capítulo 09''')
    n.secao("6 · 🖼️ Representação visual")
    n.visual('ver_fluxo(["Registros", "Organização", "Processamento", "Indicadores", "Relatório", "Decisão humana"], "Do dado ao conhecimento")')
    n.secao("7 · 📝 Algoritmo", """
    ```text
    concluidos = 0
    para l em laudos:
        se l["situacao"] == "concluído":
            concluidos = concluidos + 1
    percentual = concluidos / tamanho(laudos) * 100
    ```
    """)
    n.previsao("Qual é o percentual de laudos concluídos (sem o %)?", "percentual", "3 de 5.")
    n.secao("8 · 💻 Código e 9 · ▶️ Execução")
    n.code('''concluidos = 0
por_setor = {}
for l in laudos:
    if l["situacao"] == "concluído":
        concluidos = concluidos + 1
    por_setor[l["setor"]] = por_setor.get(l["setor"], 0) + 1
percentual = round(concluidos / len(laudos) * 100, 1)

print("RELATÓRIO DE SITUAÇÃO · IP-0062/2026-DFRM (fictício)")
print("-" * 52)
print("Laudos concluídos:", concluidos, "de", len(laudos), f"({percentual} %)")
print("Laudos por setor:", por_setor)
print("Diligências:", diligencias["cumpridas"], "cumpridas,", diligencias["pendentes"], "pendentes")
print("Termos de declaração:", depoimentos, "| Documentos recebidos:", documentos)
print("Pendências de conferência de materiais:", pendencias_conferencia)
print("-" * 52)
print("Situação: em andamento. Conclusões dependem da autoridade competente.")''')
    n.conferencia()
    n.visual('''ver_barras(por_setor, "Laudos por setor", "laudos")
ver_barras({"laudos concluídos": concluidos, "laudos em andamento": len(laudos) - concluidos,
            "diligências cumpridas": diligencias["cumpridas"], "diligências pendentes": diligencias["pendentes"]},
           "Painel do inquérito (fictício)", "quantidade")''', "Painel")
    n.secao("10 · 🧪 Experimentação")
    n.code('''novos_concluidos = 1 #@param {type:"slider", min:0, max:2}
simulado = concluidos + novos_concluidos
print("Se mais", novos_concluidos, "laudo(s) forem concluídos:", round(simulado / len(laudos) * 100, 1), "%")''')
    n.secao("11 · 💬 Explicação", "O relatório **resume registros**. Ele mostra andamento e pendências, que são **informação para a gestão**; não diz quem fez o quê.")
    n.secao("12 · 🛠️ Desafio")
    n.construir("Guarde em `resultado` a lista dos **identificadores** dos laudos em andamento.", 'resultado = None   # 🛠️ filtre por situacao\nprint(resultado)', '["LAU-CRIM-08/2026", "LAU-PAP-03/2026"]', "Comece com [] e use append(l['id']).")
    _fecho(n, 10, "andamento de laudos, diligências, termos e documentos", "as linhas investigativas (fora do escopo do programa)", "laudos em andamento; diligências pendentes; divergências de materiais",
           "Indicadores e painéis são o produto do **Business Intelligence**. Big Data, Engenharia de Dados e IA ampliam a escala, mas a **decisão continua humana** e precisa de **governança**, **qualidade dos dados** e **responsabilidade**.")
    return n

def indice():
    n = NB("🕵️ Caso Rio Morto", "Um estudo de caso fictício para aprender Python do registro ao conhecimento",
           selo="📖 Estudo de caso fictício", refs=[("Laboratório virtual", "colab")])
    n.md(AVISO)
    n.secao("🎬 A história", """
    Na noite de 14/03/2026, o **Vereador X**, do município fictício de **Rio Morto**, foi encontrado sem vida às margens da Estrada Fictícia da Serra Velha. A partir daí, plantão, cartório, investigação, inteligência, operações e polícia técnico-científica produzem **registros**.

    Ao longo de 11 capítulos você vai **organizar** esses registros com Python: variáveis, condicionais, listas, tuplas, repetição e dicionários. O objetivo **não** é resolver o caso, e sim mostrar como dados bem organizados apoiam o trabalho profissional.
    """)
    n.md(FICHA)
    linhas = "\n".join(f"| [{i:02d}]({COLAB}{PASTA}{c[0]}.ipynb) | {c[1]} | {c[2]} | {c[3]} |" for i, c in enumerate(CAPITULOS))
    n.secao("📚 Capítulos", "| Cap. | Título | Conceito de Python | Grupo |\n|---|---|---|---|\n" + linhas)
    n.visual('ver_linha_do_tempo([("Cap. 00-01", "registro inicial e condições", "Plantão"), ("Cap. 02-03", "vestígios e termos", "Perícia e SI"), ("Cap. 04-05", "diligências e linha do tempo", "Gestão e SI"), ("Cap. 06-07", "documentos e operação", "NI e OP"), ("Cap. 08-09", "dados digitais e cruzamentos", "CRIM e NI"), ("Cap. 10", "indicadores e relatório", "GES")], "Percurso do caso")', "Percurso")
    n.secao("👥 Modalidade em grupo", """
    | Grupo | Capítulos principais | Entrega |
    |---|---|---|
    | Delegacia e plantão | 00 · 01 | registro inicial conferido |
    | Investigação | 03 · 05 | termos e linha do tempo |
    | Inteligência | 06 · 09 | agrupamentos e conferências |
    | Operações | 07 | quantitativos da operação |
    | Polícia técnico-científica | 02 · 08 | vestígios e tabela do laudo |
    | Análise de dados e gestão | 04 · 10 | indicadores e relatório |

    Cada capítulo segue as mesmas **15 etapas**: situação → papel do grupo → conceito → pergunta → dados → representação visual → algoritmo → código → execução → experimentação → explicação → desafio → fatos, hipóteses e lacunas → conexão com dados → encerramento.
    """)
    n.secao("🔐 Identificadores usados em todo o caso", """
    `RO-0147/2026-DFRM` · `IP-0062/2026-DFRM` · vestígios `VST-01…06` · termos `DEP-01…04` (pessoas `T-01…04`) · diligências `DIL-01…06` · documentos `DOC-01…08` · Operação Serra Velha · autos `APF-0031/2026` e `APF-0032/2026` · materiais `M-01…05` com lacres `LC-1001…1005` · aparelho `DSP-01` · laudos `LAU-CRIM`, `LAU-ML`, `LAU-PAP`.
    """)
    return n

NOTEBOOKS_RIO = {"indice": indice}
for _i, _f in enumerate([cap00, cap01, cap02, cap03, cap04, cap05, cap06, cap07, cap08, cap09, cap10]):
    NOTEBOOKS_RIO[CAPITULOS[_i][0]] = _f
