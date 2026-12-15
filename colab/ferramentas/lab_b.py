# Laboratório virtual: notebooks 06 a 10
from nb import NB, REPO, COLAB

def nb06():
    n = NB("🗂️ Dicionários", "Buscar pelo nome do campo, contar e agrupar",
           refs=[("12 · Dicionários", "12-dicionarios")])
    n.secao("🧩 Atividade 1 · A ficha de um inquérito", """
    **📍 Contexto.** A capa de um inquérito fictício tem **campos com nome**: número, unidade, natureza, situação. Ninguém procura "o campo número 2"; procura "Situação".

    **🧠 Raciocínio.** O **dicionário** guarda pares **chave → valor** e permite buscar pela chave.
    """)
    n.code('''ficha = {
    "numero": "IP-0210/2026",
    "unidade": "Delegacia Especializada Fictícia",
    "natureza": "estelionato",
    "volumes": 2,
    "relatado": False,
}

print(ficha["numero"])            # ler pela chave
ficha["volumes"] = 3              # atualizar (a chave existe)
ficha["responsavel"] = "Equipe B" # incluir (a chave é nova)
print("situacao" in ficha)        # a chave existe?
print(ficha.get("situacao", "não informada"))''')
    n.visual('ver_dicionario(ficha, "ficha", destaque="responsavel")')
    n.md("**🧪 Experimentar:** escolha uma chave e veja o valor e o tipo.")
    n.code('''chave = "natureza" #@param ["numero", "unidade", "natureza", "volumes", "relatado", "responsavel", "situacao"]
if chave in ficha:
    print(chave, "->", ficha[chave], "| tipo:", type(ficha[chave]).__name__)
else:
    print(chave, "não existe na ficha. Com ficha[chave] daria KeyError; com get(), não.")''')
    n.previsao("Qual é o **tipo** do valor da chave `\"relatado\"`?", 'type(ficha["relatado"]).__name__', "False é um valor lógico: bool.")
    n.conferencia()
    n.secao("🧩 Atividade 2 · `keys()`, `values()` e `items()`")
    n.code('''print("keys():  ", list(ficha.keys()))
print("values():", list(ficha.values()))
for chave, valor in ficha.items():
    print(" ", chave, "=", valor)''')
    n.visual('''ver_tabela(["método", "entrega", "uso típico"],
           [["keys()", "só as chaves", "quais campos existem?"], ["values()", "só os valores", "somar ou conferir valores"],
            ["items()", "pares (chave, valor)", "percorrer a ficha inteira"]], "Três formas de percorrer")''')
    n.secao("🧩 Atividade 3 · Contar por natureza (registros de ocorrência)", """
    **📍 Contexto.** A delegacia distrital fictícia quer saber **quantos registros de cada natureza** foram feitos no dia.

    **📝 Algoritmo:**
    ```text
    contagem = {}
    para natureza em naturezas:
        se natureza em contagem:
            contagem[natureza] = contagem[natureza] + 1
        senão:
            contagem[natureza] = 1
    ```
    """)
    n.code('''naturezas = ["furto", "perda de documento", "furto", "estelionato", "furto",
             "perda de documento", "estelionato", "dano", "furto"]

contagem = {}
for natureza in naturezas:
    if natureza in contagem:
        contagem[natureza] = contagem[natureza] + 1
    else:
        contagem[natureza] = 1
    print("leu", natureza, "->", contagem)

print("Resultado:", contagem)''')
    n.visual('ver_barras(contagem, "Registros por natureza (fictício)", "registros")', "Gráfico")
    n.previsao("Quantos registros de `\"furto\"`?", 'contagem["furto"]', "Cada vez que 'furto' aparece, o contador dessa chave soma 1.")
    n.conferencia()
    n.secao("🧩 Atividade 4 · Somar por categoria: horas de escala por equipe", """
    **📍 Contexto.** Na gestão de equipes, cada registro de escala fictício é uma tupla `(equipe, horas)`. Queremos o **total de horas por equipe**.
    `get(chave, 0)` devolve o valor atual ou 0 se a chave ainda não existe.
    """)
    n.code('''escalas = [("Equipe A", 12), ("Equipe B", 24), ("Equipe A", 12), ("Equipe C", 6), ("Equipe B", 12)]

horas = {}
for equipe, h in escalas:
    horas[equipe] = horas.get(equipe, 0) + h

for equipe, total in horas.items():
    print(equipe, "->", total, "h")''')
    n.visual('ver_barras(horas, "Horas de escala por equipe (fictício)", "horas")', "Gráfico")
    n.construir("""
    A Criminalística fictícia recebeu as requisições abaixo. Monte um dicionário `resultado` com a **quantidade de exames por tipo**.
    """, '''exames = ["local", "documentoscopia", "local", "balística", "documentoscopia", "local"]
resultado = None   # 🛠️ crie um dicionário vazio e conte com for + if/else (ou get)
print(resultado)''', '{"local": 3, "documentoscopia": 2, "balística": 1}', "A chave é o tipo de exame; o valor, o contador.")
    n.secao("📌 Resumo visual", """
    - `{chave: valor}`; acesso por **chave**; `d[k] = v` altera ou inclui.
    - `in` pergunta; `get(k, padrão)` lê sem erro; `d[k_inexistente]` gera `KeyError`.
    - `keys()`, `values()`, `items()`.
    - **Contar** (categoria → contador) e **somar** (categoria → acumulador).

    🔗 **Ponte com o MBA:** "agrupar por" (*group by*) em SQL e em ferramentas de **BI** é exatamente este padrão.
    """)
    return n

def nb07():
    n = NB("🧮 Estruturas de dados combinadas", "A mesma tabela representada de quatro formas",
           refs=[("10 · Listas", "10-listas"), ("11 · Tuplas", "11-tuplas"), ("12 · Dicionários", "12-dicionarios")])
    n.secao("🧩 Atividade 1 · Uma tabela de procedimentos", """
    **📍 Contexto.** A gestão de procedimentos de uma unidade fictícia mantém uma pequena tabela:

    | número | natureza | situação | dias |
    |---|---|---|---|
    | IP-201 | furto | em andamento | 12 |
    | IP-202 | estelionato | relatado | 40 |
    | IP-203 | furto | pendente | 25 |
    | IP-204 | dano | em andamento | 5 |

    **❓ Problema.** Como guardar uma **tabela** em Python? Há várias formas, cada uma com vantagens.
    """)
    n.code('''# 1) lista de listas: cada linha é uma lista (acesso por posição)
como_listas = [["IP-201", "furto", "em andamento", 12],
               ["IP-202", "estelionato", "relatado", 40],
               ["IP-203", "furto", "pendente", 25],
               ["IP-204", "dano", "em andamento", 5]]

# 2) lista de tuplas: cada linha é um registro fixo
como_tuplas = [("IP-201", "furto", "em andamento", 12),
               ("IP-202", "estelionato", "relatado", 40),
               ("IP-203", "furto", "pendente", 25),
               ("IP-204", "dano", "em andamento", 5)]

# 3) lista de dicionários: cada linha tem campos com nome
como_dicionarios = [
    {"numero": "IP-201", "natureza": "furto", "situacao": "em andamento", "dias": 12},
    {"numero": "IP-202", "natureza": "estelionato", "situacao": "relatado", "dias": 40},
    {"numero": "IP-203", "natureza": "furto", "situacao": "pendente", "dias": 25},
    {"numero": "IP-204", "natureza": "dano", "situacao": "em andamento", "dias": 5},
]

# 4) dicionário de listas: cada COLUNA é uma lista
como_colunas = {"numero": ["IP-201", "IP-202", "IP-203", "IP-204"],
                "dias":   [12, 40, 25, 5]}

print("Situação do 3º procedimento:")
print("  lista de listas:      ", como_listas[2][2])
print("  lista de tuplas:      ", como_tuplas[2][2])
print("  lista de dicionários: ", como_dicionarios[2]["situacao"])
print("Dias do 3º (por coluna):", como_colunas["dias"][2])''')
    n.visual('''ver_tabela(["forma", "acesso à situação do 3º", "vantagem", "cuidado"],
           [["lista de listas", "t[2][2]", "simples, pode mudar", "decorar a posição de cada coluna"],
            ["lista de tuplas", "t[2][2]", "registro fixo", "não altera; posição também"],
            ["lista de dicionários", 't[2]["situacao"]', "campos com nome, legível", "mais texto para escrever"],
            ["dicionário de listas", 'd["dias"][2]', "cálculos por coluna", "listas precisam ter o mesmo tamanho"]],
           "Quatro representações da mesma tabela")''')
    n.previsao('Qual é o valor de `como_dicionarios[1]["natureza"]`?', 'como_dicionarios[1]["natureza"]', "Índice 1 = segunda linha; depois a chave 'natureza'.")
    n.conferencia()
    n.secao("🧩 Atividade 2 · Filtrar, contar e agrupar (lista de dicionários)", """
    **📍 Contexto.** A gestão quer: os procedimentos **com mais de N dias**, quantos estão **em andamento** e a soma de dias **por natureza**.
    """)
    n.code('''limite = 20 #@param {type:"slider", min:0, max:45}

print("Mais de", limite, "dias:")
for p in como_dicionarios:
    if p["dias"] > limite:
        print("  ", p["numero"], p["dias"], "dias")

em_andamento = 0
for p in como_dicionarios:
    if p["situacao"] == "em andamento":
        em_andamento = em_andamento + 1
print("Em andamento:", em_andamento)

dias_por_natureza = {}
for p in como_dicionarios:
    dias_por_natureza[p["natureza"]] = dias_por_natureza.get(p["natureza"], 0) + p["dias"]
print("Dias por natureza:", dias_por_natureza)''')
    n.visual('ver_tabela(["numero", "natureza", "situacao", "dias"], [[p["numero"], p["natureza"], p["situacao"], p["dias"]] for p in como_dicionarios if p["dias"] > limite], f"Filtro: dias > {limite}")', "Resultado do filtro")
    n.secao("🧩 Atividade 3 · Dicionário que contém listas", """
    **📍 Contexto.** Para cada operação fictícia, a logística guarda a **lista de viaturas** empregadas.
    """)
    n.code('''viaturas_por_operacao = {
    "Operação Aurora": ["VTR-01", "VTR-04", "VTR-07"],
    "Operação Brisa":  ["VTR-02"],
    "Operação Cais":   ["VTR-01", "VTR-03"],
}

for operacao, viaturas in viaturas_por_operacao.items():
    print(operacao, "->", len(viaturas), "viatura(s):", viaturas)

viaturas_por_operacao["Operação Brisa"].append("VTR-05")
print("Depois do append:", viaturas_por_operacao["Operação Brisa"])''')
    n.construir("""
    Os bens apreendidos fictícios estão numa lista de dicionários. Calcule o **total de itens por setor de guarda** e guarde o dicionário em `resultado`.
    """, '''bens = [{"lacre": "L-01", "setor": "Depósito 1", "itens": 4},
        {"lacre": "L-02", "setor": "Depósito 2", "itens": 10},
        {"lacre": "L-03", "setor": "Depósito 1", "itens": 6}]
resultado = None   # 🛠️ some bem["itens"] por bem["setor"]
print(resultado)''', '{"Depósito 1": 10, "Depósito 2": 10}', "Use get(setor, 0) + itens.")
    n.secao("📌 Resumo visual", """
    | Forma | Quando faz sentido |
    |---|---|
    | lista de listas | tabelas simples que mudam |
    | lista de tuplas | registros fixos |
    | **lista de dicionários** | registros com **campos com nome** (o formato mais comum para dados de sistemas) |
    | dicionário de listas | cálculos por **coluna** |

    🔗 **Ponte com o MBA:** dados em **JSON** (APIs, sistemas) chegam como listas de dicionários; tabelas de **pandas** são organizadas por colunas, como o dicionário de listas. Aqui você já entende o que existe por baixo.
    """)
    return n

def nb08():
    n = NB("🔤 Do português estruturado ao Python", "A troca de palavras e a leitura de mensagens de erro",
           refs=[("13 · Do português ao Python", "13-do-portugues-ao-python")])
    n.secao("🧩 Atividade 1 · A troca de palavras", """
    | Português estruturado | Python |
    |---|---|
    | `escreva(...)` | `print(...)` |
    | `leia()` | `input()` |
    | `inteiro(x)`, `real(x)`, `texto(x)`, `tipo(x)` | `int(x)`, `float(x)`, `str(x)`, `type(x)` |
    | `Verdadeiro`, `Falso` | `True`, `False` |
    | `e`, `ou`, `não` | `and`, `or`, `not` |
    | `se`, `senão se`, `senão` | `if`, `elif`, `else` |
    | `enquanto` | `while` |
    | `para i em intervalo(1, 6):` | `for i in range(1, 6):` |
    | `tamanho(notas)`, `notas.adicionar(8)` | `len(notas)`, `notas.append(8)` |
    | `para nota em notas:` | `for nota in notas:` |
    | `"Participante A" em notas` | `"Participante A" in notas` |
    | `para nome, nota em notas.itens():` | `for nome, nota in notas.items():` |
    | `[ ]`, `( )`, `{ }`, operadores, dois-pontos, recuo | **os mesmos** |
    """)
    n.secao("🧩 Atividade 2 · Lado a lado: média de duas avaliações de capacitação", """
    ```text
    nota1 = real(leia())
    nota2 = real(leia())
    media = (nota1 + nota2) / 2
    se media >= 7:
        escreva("Aprovado")
    senão:
        escreva("Em recuperação")
    ```
    No Colab, `leia()` vira um **campo de formulário** (no terminal seria `input()`).
    """)
    n.code('''nota1 = 7.5 #@param {type:"number"}
nota2 = 6.0 #@param {type:"number"}
media = (nota1 + nota2) / 2
print("Média:", media)
if media >= 7:
    print("Aprovado")
else:
    print("Em recuperação")''')
    n.visual('ver_decisao("media >= 7", media >= 7, "Aprovado", "Em recuperação")')
    n.secao("🧩 Atividade 3 · Qual é a palavra em Python?", "Escolha a tradução em cada lista e execute para conferir.")
    n.code('''#@title 🎯 Quiz da troca de palavras { display-mode: "form" }
escreva = "escolha" #@param ["escolha", "print", "write", "echo"]
senao_se = "escolha" #@param ["escolha", "else if", "elif", "elseif"]
adicionar = "escolha" #@param ["escolha", "add", "append", "insert"]
itens = "escolha" #@param ["escolha", "items", "itens", "values"]
_gab = {"escreva": "print", "senão se": "elif", "adicionar": "append", "itens()": "items"}
for _p, _r in zip(_gab, [escreva, senao_se, adicionar, itens]):
    conferir(_r, _gab[_p], f"'{_p}' vira '{_gab[_p]}'.") if _r != "escolha" else print(_p, "→ escolha uma opção")''', form=True)
    n.secao("🩺 Atividade 4 · Ler mensagens de erro (de baixo para cima)", """
    Cada célula abaixo tem **um erro de propósito**. Antes de executar, **preveja o tipo** do erro. Depois leia a **última linha**: ela traz o tipo e a mensagem.
    """)
    n.code('''total = 10
print(Total)        # NameError: maiúscula importa''', erro=True)
    n.code('''unidades = ["Alfa", "Bravo", "Charlie"]
print(unidades[3])  # IndexError: o último índice é 2''', erro=True)
    n.code('''ficha = {"numero": "IP-0210/2026"}
print(ficha["situacao"])  # KeyError: chave inexistente''', erro=True)
    n.code('''soma, quantidade = 0, 0
print(soma / quantidade)  # ZeroDivisionError''', erro=True)
    n.visual('''ver_tabela(["última linha começa com", "causa típica", "correção"],
           [["NameError", "nome não existe (digitação)", "conferir o nome exato"], ["SyntaxError", "faltou : ou parêntese", "completar a escrita"],
            ["IndentationError", "recuo errado", "4 espaços no bloco"], ["TypeError", "tipos que não combinam", "converter com int()/str()"],
            ["ValueError", "valor não converte", "conferir o que foi digitado"], ["IndexError", "posição fora da lista", "usar len() - 1"],
            ["KeyError", "chave inexistente", "in ou get()"], ["ZeroDivisionError", "divisão por zero", "testar antes de dividir"]], "Guia rápido de erros")''')
    n.previsao("No código `int(\"doze\")`, qual é o **tipo** do erro? (só o nome, por exemplo `TypeError`)", '"ValueError"', "O texto 'doze' não pode virar número inteiro.")
    n.code('''try:
    int("doze")
except ValueError as erro:
    print("ValueError:", erro)''')
    n.conferencia()
    n.construir("""
    Traduza para Python e guarde em `resultado` a quantidade de valores maiores que 7:
    ```text
    notas = [8, 6.5, 9, 7, 10]
    acima = 0
    para nota em notas:
        se nota > 7:
            acima = acima + 1
    ```
    """, '''notas = [8, 6.5, 9, 7, 10]
resultado = None   # 🛠️ traduza o algoritmo; no fim, resultado = acima
print(resultado)''', "3", "Lembre: 'maior que 7' não inclui o 7.")
    n.secao("📌 Resumo visual", """
    - Mesmo raciocínio, outro vocabulário. Estrutura, operadores, dois-pontos e recuo são **os mesmos**.
    - Erro? Leia a **última linha** (tipo + mensagem), depois o número da linha, corrija e execute de novo.
    """)
    return n

def nb09():
    n = NB("🛡️ Aplicações na atividade policial", "Fundamentos de Python em situações de diferentes áreas",
           refs=[("06 · Aplicações práticas", "06-aplicacoes-praticas"), ("12 · Dicionários", "12-dicionarios")])
    n.md("""
    > Cada situação abaixo é **fictícia** e se limita a **organizar, conferir, contar e calcular**. As decisões continuam sendo profissionais.

    | # | Área | Fundamento principal |
    |---|---|---|
    | 1 | Plantão policial | contagem por turno (dicionário) |
    | 2 | Gestão de equipes e recursos | acumulador e média |
    | 3 | Administração e logística | filtro com `if` em lista |
    | 4 | Criminalística | prazos e condicionais |
    | 5 | Medicina Legal | indicador recebidas × concluídas |
    | 6 | Papiloscopia | lista de tuplas e maior valor |
    | 7 | Controle de bens apreendidos | conferência de campos faltantes |
    | 8 | Cumprimento de mandados (gestão) | situação administrativa por unidade |
    """)
    n.secao("1 · Plantão policial: registros por turno")
    n.code('''turnos = ["manhã", "tarde", "noite", "noite", "manhã", "noite", "tarde", "noite"]

por_turno = {}
for t in turnos:
    por_turno[t] = por_turno.get(t, 0) + 1
print(por_turno)''')
    n.visual('ver_barras(por_turno, "Registros por turno (fictício)", "registros")', "Gráfico")
    n.secao("2 · Gestão de equipes: horas extras na semana")
    n.code('''horas = [8, 10, 12, 8, 9] #@param {type:"raw"}
jornada = 8

extras = 0
for h in horas:
    if h > jornada:
        extras = extras + (h - jornada)
print("Horas extras na semana:", extras)
print("Média diária:", sum(horas) / len(horas))''')
    n.md("**🧪 Experimentar:** o campo acima aceita uma lista. Troque por `[8, 8, 8, 8, 8]` e execute.")
    n.secao("3 · Administração e logística: viaturas para revisão")
    n.code('''viaturas = [("VTR-01", 9800), ("VTR-02", 15200), ("VTR-03", 10050), ("VTR-04", 4300)]
limite_km = 10000 #@param {type:"slider", min:1000, max:20000, step:500}

for prefixo, km in viaturas:
    if km >= limite_km:
        print(prefixo, "-> agendar revisão (", km, "km )")''')
    n.secao("4 · Criminalística: fila de laudos e prazos")
    n.code('''laudos = [{"id": "LAU-11", "dias": 3}, {"id": "LAU-12", "dias": 9}, {"id": "LAU-13", "dias": 11}, {"id": "LAU-14", "dias": 6}]
prazo = 10 #@param {type:"slider", min:1, max:15}

for l in laudos:
    if l["dias"] > prazo:
        situacao = "prazo excedido"
    elif l["dias"] >= prazo - 2:
        situacao = "próximo do prazo"
    else:
        situacao = "no prazo"
    print(l["id"], "|", l["dias"], "dias |", situacao)''')
    n.secao("5 · Medicina Legal: indicador de conclusão")
    n.code('''recebidas = {"seg": 14, "ter": 11, "qua": 16, "qui": 12, "sex": 15}
concluidas = {"seg": 12, "ter": 11, "qua": 13, "qui": 12, "sex": 10}

total_r, total_c = 0, 0
for dia in recebidas:
    total_r = total_r + recebidas[dia]
    total_c = total_c + concluidas[dia]
    print(dia, ":", concluidas[dia], "de", recebidas[dia])
print("Taxa de conclusão na semana:", round(total_c / total_r * 100, 1), "%")''')
    n.previsao("Qual foi a taxa de conclusão na semana (com uma casa decimal, sem o %)?", "round(total_c / total_r * 100, 1)", "58 concluídas de 68 recebidas.")
    n.conferencia()
    n.secao("6 · Papiloscopia: identificações civis por posto")
    n.code('''postos = [("Posto 1", 120), ("Posto 2", 95), ("Posto 3", 143)]
maior_posto, maior = postos[0]
for posto, qtd in postos:
    if qtd > maior:
        maior_posto, maior = posto, qtd
print("Maior volume:", maior_posto, "com", maior)''')
    n.secao("7 · Bens apreendidos: campos não preenchidos")
    n.code('''bens = [{"lacre": "L-301", "descricao": "aparelho celular", "setor": "Depósito 1"},
        {"lacre": "L-302", "descricao": "", "setor": "Depósito 2"},
        {"lacre": "",      "descricao": "documentos diversos", "setor": "Depósito 1"}]

pendencias = 0
for i in range(len(bens)):
    for campo, valor in bens[i].items():
        if valor == "":
            print("Registro", i + 1, "-> campo vazio:", campo)
            pendencias = pendencias + 1
print("Campos a completar:", pendencias)''')
    n.secao("8 · Cumprimento de mandados: situação administrativa por unidade", """
    > Apenas o **controle administrativo** do expediente (recebido, cumprido, devolvido). Nada aqui decide ou planeja diligências.
    """)
    n.code('''mandados = [("Unidade A", "cumprido"), ("Unidade B", "recebido"), ("Unidade A", "recebido"),
            ("Unidade C", "devolvido"), ("Unidade A", "cumprido"), ("Unidade B", "cumprido")]

resumo = {}
for unidade, situacao in mandados:
    if unidade not in resumo:
        resumo[unidade] = {}
    resumo[unidade][situacao] = resumo[unidade].get(situacao, 0) + 1

for unidade, contagem in resumo.items():
    print(unidade, contagem)''')
    n.md("> 💡 `resumo` é um **dicionário de dicionários**: para cada unidade, uma pequena contagem por situação.")
    n.construir("""
    Atendimento ao cidadão: os tempos de espera (em minutos) estão na lista abaixo. Calcule a **média** com uma casa decimal e guarde em `resultado`.
    """, '''esperas = [12, 25, 8, 30, 15]
resultado = None   # 🛠️ acumulador + contador (ou sum e len), depois round(..., 1)
print(resultado)''', "round(sum([12, 25, 8, 30, 15]) / 5, 1)", "Some os tempos e divida pela quantidade.")
    return n

def nb10():
    n = NB("🕛 24 horas de atividade policial", "Dos registros à informação: dinâmica integradora",
           selo="🧪 Dinâmica integradora", refs=[("Parte 1", "PARTE_1.md"), ("Parte 2", "PARTE_2.md")])
    n.md("""
    ## 📍 O cenário

    Em uma região fictícia, as unidades produziram **registros** durante 24 horas: plantão, cartório, investigação, operações, inteligência, perícia e gestão. Cada registro é um **dicionário**; o conjunto é uma **lista de dicionários**.

    **Modalidade coletiva (opcional):** divida a turma em grupos. Cada grupo resolve uma tarefa e apresenta o resultado; no fim, o painel consolida tudo.

    | Grupo | Tarefa |
    |---|---|
    | Delegacia e plantão | T1 · contabilizar registros de ocorrência |
    | Cartório | T2 · conferir campos de autos de prisão em flagrante |
    | Investigação | T3 · organizar documentos de procedimentos |
    | Operações | T4 · consolidar quantitativos administrativos |
    | Inteligência e análise | T5 · agrupar por natureza e unidade |
    | Polícia técnico-científica | T6 · requisições e exames |
    | Gestão | T7 · pendências e indicadores |
    """)
    n.code('''# Dados fictícios das 24 horas (lista de dicionários)
registros = [
    {"hora": "00:40", "unidade": "DP Fictícia 1", "tipo": "RO", "natureza": "furto", "pendente": False},
    {"hora": "02:15", "unidade": "DP Fictícia 2", "tipo": "RO", "natureza": "perda de documento", "pendente": False},
    {"hora": "03:50", "unidade": "DP Fictícia 1", "tipo": "APF", "natureza": "furto", "pendente": True},
    {"hora": "06:10", "unidade": "DP Fictícia 3", "tipo": "RO", "natureza": "estelionato", "pendente": False},
    {"hora": "08:30", "unidade": "DP Fictícia 2", "tipo": "requisição de exame", "natureza": "local", "pendente": True},
    {"hora": "09:05", "unidade": "DP Fictícia 1", "tipo": "RO", "natureza": "furto", "pendente": False},
    {"hora": "10:20", "unidade": "DP Fictícia 3", "tipo": "documento", "natureza": "ofício", "pendente": True},
    {"hora": "11:45", "unidade": "DP Fictícia 2", "tipo": "operação", "natureza": "cumprimento de mandados", "pendente": False},
    {"hora": "13:00", "unidade": "DP Fictícia 1", "tipo": "requisição de exame", "natureza": "documentoscopia", "pendente": False},
    {"hora": "14:35", "unidade": "DP Fictícia 3", "tipo": "RO", "natureza": "dano", "pendente": False},
    {"hora": "15:10", "unidade": "DP Fictícia 2", "tipo": "APF", "natureza": "receptação", "pendente": False},
    {"hora": "16:40", "unidade": "DP Fictícia 1", "tipo": "documento", "natureza": "relatório", "pendente": False},
    {"hora": "18:05", "unidade": "DP Fictícia 3", "tipo": "RO", "natureza": "furto", "pendente": True},
    {"hora": "19:30", "unidade": "DP Fictícia 2", "tipo": "requisição de exame", "natureza": "local", "pendente": False},
    {"hora": "21:15", "unidade": "DP Fictícia 1", "tipo": "operação", "natureza": "fiscalização administrativa", "pendente": False},
    {"hora": "23:20", "unidade": "DP Fictícia 2", "tipo": "RO", "natureza": "estelionato", "pendente": False},
]
print("Registros nas 24 horas:", len(registros))''')
    n.visual('ver_linha_do_tempo([(r["hora"], r["tipo"] + " · " + r["natureza"], r["unidade"]) for r in registros], "As 24 horas, em ordem")', "Linha do tempo")
    n.secao("T1 · Contabilizar registros de ocorrência (RO)")
    n.code('''total_ro = 0
for r in registros:
    if r["tipo"] == "RO":
        total_ro = total_ro + 1
print("Registros de ocorrência:", total_ro)''')
    n.previsao("Quantos registros do tipo `RO` existem?", "total_ro", "Conte as linhas com tipo 'RO' na linha do tempo.")
    n.conferencia()
    n.secao("T2 · Conferir campos administrativos de autos de prisão em flagrante", """
    Uma ficha complementar traz a conferência de campos de cada APF fictício. O programa lista o que **falta preencher**; a análise jurídica é da autoridade competente.
    """)
    n.code('''apfs = [
    {"numero": "APF-031", "nota_de_culpa": True, "comunicacao_familia": True, "comunicacao_juizo": False},
    {"numero": "APF-032", "nota_de_culpa": True, "comunicacao_familia": True, "comunicacao_juizo": True},
]
for apf in apfs:
    faltando = []
    for campo, ok in apf.items():
        if campo != "numero" and ok == False:
            faltando.append(campo)
    if len(faltando) == 0:
        print(apf["numero"], "-> campos completos")
    else:
        print(apf["numero"], "-> completar:", faltando)''')
    n.secao("T3 · Organizar documentos de procedimentos")
    n.code('''documentos = []
for r in registros:
    if r["tipo"] == "documento":
        documentos.append((r["hora"], r["natureza"], r["unidade"]))
for hora, nome, unidade in documentos:
    print(hora, "|", nome, "|", unidade)''')
    n.secao("T4 · Consolidar quantitativos administrativos de operações")
    n.code('''operacoes = 0
for r in registros:
    if r["tipo"] == "operação":
        operacoes = operacoes + 1
        print(r["hora"], r["natureza"], "-", r["unidade"])
print("Operações registradas:", operacoes)''')
    n.secao("T5 · Agrupar por natureza e por unidade")
    n.code('''tipo_escolhido = "RO" #@param ["RO", "APF", "requisição de exame", "documento", "operação"]

por_natureza = {}
por_unidade = {}
for r in registros:
    if r["tipo"] == tipo_escolhido:
        por_natureza[r["natureza"]] = por_natureza.get(r["natureza"], 0) + 1
    por_unidade[r["unidade"]] = por_unidade.get(r["unidade"], 0) + 1
print("Naturezas de", tipo_escolhido, ":", por_natureza)
print("Registros por unidade:", por_unidade)''')
    n.visual('ver_barras(por_natureza, f"Naturezas — tipo {tipo_escolhido}", "registros")', "Gráfico")
    n.secao("T6 · Contabilizar requisições e exames")
    n.code('''exames = {}
for r in registros:
    if r["tipo"] == "requisição de exame":
        exames[r["natureza"]] = exames.get(r["natureza"], 0) + 1
print("Requisições por tipo de exame:", exames)''')
    n.secao("T7 · Pendências e indicadores simples")
    n.code('''pendentes = 0
for r in registros:
    if r["pendente"]:
        pendentes = pendentes + 1

percentual = round(pendentes / len(registros) * 100, 1)
print("Pendências:", pendentes, "de", len(registros), f"({percentual} %)")''')
    n.previsao("Qual é o percentual de pendências (uma casa decimal, sem o %)?", "percentual", "Pendentes divididos pelo total, vezes 100.")
    n.conferencia()
    n.secao("📊 Painel consolidado")
    n.code('''tipos = {}
for r in registros:
    tipos[r["tipo"]] = tipos.get(r["tipo"], 0) + 1

print("=== RESUMO DAS 24 HORAS (dados fictícios) ===")
print("Total de registros:", len(registros))
for t, q in tipos.items():
    print(" ", t, ":", q)
print("Pendências:", pendentes, f"({percentual} %)")''')
    n.visual('''ver_barras(tipos, "Registros por tipo nas 24 horas", "registros")
ver_barras(por_unidade, "Registros por unidade", "registros")''', "Painel")
    n.secao("🔗 Dos registros à informação", """
    | O que fizemos | Nome no mundo dos dados |
    |---|---|
    | lista de dicionários com campos padronizados | **estruturação** / modelagem |
    | conferir campos vazios e pendentes | **qualidade dos dados** |
    | `for` sobre todos os registros | **processamento** |
    | `if` para separar um tipo | **filtragem** |
    | contar por categoria | **agregação** |
    | percentuais e médias | **estatística descritiva** e **indicadores** |
    | o painel final | **Business Intelligence** / Analytics |

    Big Data, Engenharia de Dados e Inteligência Artificial fazem isso em escala muito maior, mas sobre os **mesmos fundamentos**. E, como aqui, a interpretação e a decisão continuam sendo **humanas**.
    """)
    return n

NOTEBOOKS_B = {"06_dicionarios": nb06, "07_estruturas_combinadas": nb07, "08_portugues_para_python": nb08,
               "09_aplicacoes_policiais": nb09, "10_dinamica_integradora": nb10}
