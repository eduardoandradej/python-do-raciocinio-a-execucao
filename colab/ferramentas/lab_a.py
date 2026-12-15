# Laboratório virtual: notebooks 00 a 05
from nb import NB, REPO, COLAB

def nb00():
    n = NB("🧪 Bem-vindo ao laboratório virtual", "Python direto no navegador: acompanhar, experimentar e construir",
           refs=[("00 · Boas-vindas", "00-boas-vindas"), ("02 · Ambiente de execução", "02-ambiente-de-execucao")])
    n.secao("🏫 Três ambientes, um mesmo aprendizado", """
    | Ambiente | Papel | O que você faz |
    |---|---|---|
    | **GitHub** | sala de aula | lê a explicação, vê as ilustrações e o resultado esperado |
    | **Google Colab** | laboratório virtual | executa, muda valores e observa, **sem instalar nada** |
    | **Ubuntu (WSL)** | laboratório de escrita | escreve, executa e versiona programas no terminal |

    Quem tem dificuldade com o terminal pode começar por aqui. Quem já tem familiaridade pode ir direto para a construção dos programas.
    """)
    n.visual('ver_fluxo(["GitHub: compreender", "Colab: experimentar", "Ubuntu: escrever e executar"], "Os três ambientes")', "Os três ambientes")
    n.secao("▶️ Sua primeira execução", "Clique na célula abaixo e pressione `Ctrl+Enter` (ou o botão ▶️ à esquerda).")
    n.code('''print("Laboratório virtual pronto.")
print("Programar é transformar raciocínio em instruções.")''')
    n.secao("🧪 Um formulário é uma variável que você muda sem digitar código", """
    No Colab, alguns valores aparecem como **campos, listas e controles deslizantes** à direita da célula. Mude o valor e execute de novo: o código é o mesmo, o resultado muda.
    No terminal do Ubuntu, faríamos isso com `input()`; aqui, o formulário faz esse papel.
    """)
    n.code('''unidade = "Delegacia Fictícia Alfa" #@param ["Delegacia Fictícia Alfa", "Plantão Fictício Beta", "Seção Fictícia de Perícia"]
registros_no_dia = 12 #@param {type:"slider", min:0, max:50, step:1}
conferido = True #@param {type:"boolean"}

print("Unidade:", unidade)
print("Registros no dia:", registros_no_dia)
print("Conferido?", conferido)''')
    n.visual('ver_variaveis("Cada variável: nome → valor → tipo", unidade=unidade, registros_no_dia=registros_no_dia, conferido=conferido)')
    n.secao("🔮 O ciclo: Prever → Executar → Observar → Explicar → Modificar")
    n.previsao("O que o programa abaixo vai mostrar na **última linha**?", "pendentes", "Pendentes = recebidos - concluídos.")
    n.code('''recebidos = 20
concluidos = 14
pendentes = recebidos - concluidos
print("Recebidos:", recebidos)
print("Concluídos:", concluidos)
print(pendentes)''')
    n.conferencia()
    n.md("**✏️ Modificar:** troque `concluidos = 14` por `concluidos = 20` e execute de novo. O que muda na última linha?")
    n.secao("🗺️ Mapa do laboratório", f"""
    | Notebook | Tema | Módulo no GitHub |
    |---|---|---|
    | [01]({COLAB}colab/01_variaveis_e_operadores.ipynb) | variáveis, tipos e operadores | 03 · 04 |
    | [02]({COLAB}colab/02_condicionais.ipynb) | lógica e condicionais | 05 |
    | [03]({COLAB}colab/03_repeticao.ipynb) | repetição: `for`, `while`, contador, acumulador | 09 |
    | [04]({COLAB}colab/04_listas.ipynb) | listas e índices | 10 |
    | [05]({COLAB}colab/05_tuplas.ipynb) | tuplas | 11 |
    | [06]({COLAB}colab/06_dicionarios.ipynb) | dicionários | 12 |
    | [07]({COLAB}colab/07_estruturas_combinadas.ipynb) | listas de listas, de tuplas e de dicionários | 10 · 11 · 12 |
    | [08]({COLAB}colab/08_portugues_para_python.ipynb) | do português estruturado ao Python; mensagens de erro | 13 |
    | [09]({COLAB}colab/09_aplicacoes_policiais.ipynb) | aplicações na atividade policial | 06 · 09–12 |
    | [10]({COLAB}colab/10_dinamica_integradora.ipynb) | dinâmica integradora: 24 horas de atividade policial | todos |

    📖 Estudo de caso narrativo: [Caso Rio Morto]({REPO}/tree/main/colab/caso-rio-morto) · Atividade única: [Prática integrada]({REPO}/tree/main/colab/pratica-integrada)
    """)
    n.secao("⚖️ Responsabilidade", """
    Todos os dados são **fictícios**. Os programas organizam, conferem, contam e calculam: **não** decidem abordagem, suspeição, culpabilidade, uso da força, diagnóstico ou conclusão pericial. Essas decisões são sempre profissionais e humanas.
    """)
    return n

def nb01():
    n = NB("🔤 Variáveis, tipos e operadores", "Como o computador guarda e compara informações",
           refs=[("03 · Variáveis e tipos", "03-variaveis-e-tipos"), ("04 · Operadores", "04-operadores")])
    n.secao("🧩 Atividade 1 · A ficha da delegacia distrital", """
    **📍 Contexto.** Na abertura do expediente, a delegacia distrital fictícia registra quatro informações: o nome da unidade, quantos procedimentos estão em andamento, o prazo médio em dias e se a escala do dia foi conferida.

    **❓ Problema.** Cada informação tem uma **natureza** diferente. Como o Python sabe a diferença entre texto, número inteiro, número decimal e sim/não?

    **🧠 Raciocínio.** Cada informação vira uma **variável**: um nome que guarda um valor. O tipo vem do próprio valor.
    """)
    n.code('''unidade = "Delegacia Distrital Fictícia 01"   # texto        -> str
procedimentos = 37                             # inteiro      -> int
prazo_medio_dias = 12.5                        # decimal      -> float
escala_conferida = True                        # sim ou não   -> bool

print(unidade, type(unidade))
print(procedimentos, type(procedimentos))
print(prazo_medio_dias, type(prazo_medio_dias))
print(escala_conferida, type(escala_conferida))''')
    n.visual('ver_variaveis("Nome → valor → tipo", unidade=unidade, procedimentos=procedimentos, prazo_medio_dias=prazo_medio_dias, escala_conferida=escala_conferida)')
    n.previsao("Qual é o **tipo** de `\"37\"` (com aspas)? Responda só o nome do tipo, por exemplo `int`.", 'type("37").__name__', 'Aspas fazem do valor um texto, mesmo que pareça número.')
    n.code('''print(type("37"))''')
    n.conferencia()
    n.secao("🧩 Atividade 2 · O número que chegou como texto", """
    **📍 Contexto.** No atendimento ao cidadão, a quantidade de documentos é digitada num formulário. **Tudo o que é digitado chega como texto.**

    **📝 Algoritmo:**
    ```text
    digitado = leia()
    quantidade = inteiro(digitado)
    escreva(quantidade + 1)
    ```
    """)
    n.code('''digitado = "15" #@param {type:"string"}

print("Como texto:", digitado + "1")          # junta textos
if digitado.isdigit():                         # só algarismos? então dá para converter
    quantidade = int(digitado)                 # converte para número
    print("Como número:", quantidade + 1)     # soma de verdade
    print("Tipos:", type(digitado), type(quantidade))
else:
    print("'" + digitado + "' não é um número inteiro: int() daria ValueError.")''')
    n.md("**🧪 Experimentar:** digite `20` e execute. Depois digite `vinte`. Leia a **última linha** da mensagem de erro: `ValueError` quer dizer que o texto não pode virar número.")
    n.md("#### 💥 Um erro de propósito\nA célula abaixo **deve** dar erro. Leia a última linha antes de seguir.")
    n.code('''quantidade_texto = "15"
print(quantidade_texto + 1)     # texto + número: o Python não mistura''', erro=True)
    n.md("A última linha diz `TypeError: can only concatenate str (not \"int\") to str`: **tipos que não combinam**. A correção é converter: `int(quantidade_texto) + 1`.")
    n.secao("🧩 Atividade 3 · Plantão em números (operadores aritméticos)", """
    **📍 Contexto.** Um plantão fictício de 12 horas registrou ocorrências. A gestão quer o **total**, a **média por hora** e o **resto** de uma divisão de tarefas entre equipes.
    """)
    n.code('''ocorrencias = 30 #@param {type:"slider", min:0, max:60}
horas_de_plantao = 12
equipes = 4 #@param {type:"slider", min:1, max:6}

print("Média por hora:", round(ocorrencias / horas_de_plantao, 2))
print("Cada equipe recebe:", ocorrencias // equipes)     # divisão inteira
print("Sobram para redistribuir:", ocorrencias % equipes) # resto''')
    n.visual('''ver_tabela(["operador", "significado", "exemplo", "resultado"],
           [["+", "soma", "30 + 5", 30 + 5], ["-", "subtração", "30 - 5", 30 - 5], ["*", "multiplicação", "30 * 2", 30 * 2],
            ["/", "divisão", "30 / 4", 30 / 4], ["//", "divisão inteira", "30 // 4", 30 // 4], ["%", "resto", "30 % 4", 30 % 4]], "Operadores aritméticos")''')
    n.previsao("Com `ocorrencias = 30` e `equipes = 4`, quanto **sobra** para redistribuir?", "30 % 4", "30 dividido por 4 dá 7 e sobram 2.")
    n.md("*(Use os valores originais: 30 e 4.)*")
    n.code('print(30 % 4)')
    n.conferencia()
    n.secao("🧩 Atividade 4 · Comparar e combinar (relacionais e lógicos)", """
    **📍 Contexto.** Na gestão de procedimentos, a conferência administrativa pergunta: o prazo foi ultrapassado? O relatório foi juntado **e** o despacho foi assinado?

    Comparações (`==`, `!=`, `>`, `<`, `>=`, `<=`) respondem **True** ou **False**. `and`, `or` e `not` combinam respostas.
    """)
    n.code('''dias_decorridos = 35 #@param {type:"slider", min:0, max:60}
prazo_dias = 30
relatorio_juntado = True #@param {type:"boolean"}
despacho_assinado = False #@param {type:"boolean"}

print("Prazo ultrapassado?", dias_decorridos > prazo_dias)
print("Documentação completa?", relatorio_juntado and despacho_assinado)
print("Falta algum documento?", not (relatorio_juntado and despacho_assinado))''')
    n.visual('''ver_tabela(["A", "B", "A and B", "A or B", "not A"],
           [[a, b, a and b, a or b, not a] for a in (True, False) for b in (True, False)], "Tabela-verdade")''')
    n.construir("""
    A Criminalística fictícia recebeu **48** requisições de laudo e concluiu **36**. Calcule o **percentual concluído**, arredondado com uma casa decimal, e guarde em `resultado`.
    """, '''recebidas = 48
concluidas = 36
resultado = None   # 🛠️ substitua None pelo cálculo (dica: concluídas / recebidas * 100, com round(..., 1))
print(resultado)''', "round(36 / 48 * 100, 1)", "Divida concluídas por recebidas, multiplique por 100 e use round(..., 1).")
    n.secao("📌 Resumo visual", """
    | Tipo | Exemplo | Para quê |
    |---|---|---|
    | `str` | `"Delegacia Fictícia 01"` | nomes, protocolos, códigos (mesmo com números) |
    | `int` | `37` | contagens |
    | `float` | `12.5` | medidas e médias (decimal com **ponto**) |
    | `bool` | `True` / `False` | conferências de sim ou não |

    🔗 **Ponte com o MBA:** tipos bem definidos são a base da **qualidade dos dados**. Um número guardado como texto não soma, e um protocolo guardado como número perde os zeros à esquerda.
    """)
    return n

def nb02():
    n = NB("🚦 Lógica e condicionais", "Ver o caminho que o programa escolhe",
           refs=[("05 · Lógica e condicionais", "05-logica-e-condicionais")])
    n.secao("🧩 Atividade 1 · Conferência de um auto de prisão em flagrante", """
    **📍 Contexto.** No cartório, antes de encaminhar um auto de prisão em flagrante (APF) fictício, confere-se se três campos administrativos estão preenchidos.

    **❓ Problema.** O auto está **completo** ou **pendente**?

    **📝 Algoritmo:**
    ```text
    se nota_de_culpa e comunicacao_familia e comunicacao_juizo:
        escreva("Campos administrativos completos.")
    senão:
        escreva("Conferência pendente.")
    ```
    > O programa confere **preenchimento**. A análise jurídica e a decisão continuam sendo da autoridade competente.
    """)
    n.code('''nota_de_culpa = True #@param {type:"boolean"}
comunicacao_familia = True #@param {type:"boolean"}
comunicacao_juizo = False #@param {type:"boolean"}

completo = nota_de_culpa and comunicacao_familia and comunicacao_juizo

if completo:
    print("Campos administrativos completos.")
else:
    print("Conferência pendente.")''')
    n.visual('ver_decisao("nota_de_culpa and comunicacao_familia and comunicacao_juizo", completo, "Campos completos", "Conferência pendente")')
    n.md("**🧪 Experimentar:** marque as três caixas e execute de novo as duas células. O caminho verde muda de lado.")
    n.secao("🧩 Atividade 2 · Prazo de inquérito: três caminhos (`if` / `elif` / `else`)", """
    **📍 Contexto.** A gestão de procedimentos quer um **alerta de prazo** para inquéritos fictícios.

    | Situação | Mensagem |
    |---|---|
    | faltam mais de 5 dias | `Dentro do prazo.` |
    | faltam de 0 a 5 dias | `Prazo próximo do fim.` |
    | prazo ultrapassado | `Prazo vencido: verificar.` |
    """)
    n.code('''prazo_dias = 30
dias_decorridos = 27 #@param {type:"slider", min:0, max:40}
faltam = prazo_dias - dias_decorridos

if faltam > 5:
    print("Dentro do prazo.")
elif faltam >= 0:
    print("Prazo próximo do fim.")
else:
    print("Prazo vencido: verificar.")
print("Dias restantes:", faltam)''')
    n.visual('''ver_tabela(["teste (de cima para baixo)", "resultado"],
           [["faltam > 5", faltam > 5], ["faltam >= 0", faltam >= 0], ["else", "executa se nenhum acima foi True"]],
           f"faltam = {faltam}: o Python executa APENAS o primeiro bloco verdadeiro")''')
    n.previsao("Com `dias_decorridos = 27`, qual mensagem aparece? Copie a frase exatamente.", '"Prazo próximo do fim."', "Faltam 3 dias: o primeiro teste é falso e o segundo, verdadeiro.")
    n.code('''faltam = 30 - 27
if faltam > 5:
    print("Dentro do prazo.")
elif faltam >= 0:
    print("Prazo próximo do fim.")
else:
    print("Prazo vencido: verificar.")''')
    n.conferencia()
    n.md("**✏️ Modificar:** o que aconteceria se o teste `faltam >= 0` viesse **antes** de `faltam > 5`? Teste com 10 dias decorridos.")
    n.secao("🧩 Atividade 3 · Atendimento ao cidadão: `or` e `not`", """
    **📍 Contexto.** Na recepção fictícia, o atendimento tem **fila preferencial** para pessoas idosas (60+) **ou** com prioridade legal declarada. O sistema também alerta quando **não** há documento de identificação apresentado.
    """)
    n.code('''idade = 64 #@param {type:"slider", min:18, max:95}
prioridade_declarada = False #@param {type:"boolean"}
documento_apresentado = True #@param {type:"boolean"}

if idade >= 60 or prioridade_declarada:
    print("Encaminhar para a fila preferencial.")
else:
    print("Encaminhar para a fila comum.")

if not documento_apresentado:
    print("Orientar sobre a apresentação de documento.")''')
    n.construir("""
    A Medicina Legal fictícia acompanha a situação de cada requisição de exame. Escreva um `if`/`elif`/`else` que guarde em `resultado`:
    `"concluída"` se `laudo_emitido` for `True`; `"em andamento"` se o exame foi realizado mas o laudo não; e `"aguardando"` nos demais casos.
    """, '''exame_realizado = True
laudo_emitido = False

resultado = None   # 🛠️ substitua por um if / elif / else que atribua o texto correto
print(resultado)''', '"em andamento"', "Teste primeiro laudo_emitido, depois exame_realizado.")
    n.secao("📌 Resumo visual", """
    - `if` executa um bloco **se** a condição for verdadeira; `elif` testa outra; `else` cobre o resto.
    - O Python testa **de cima para baixo** e executa **só o primeiro** bloco verdadeiro: a ordem faz parte da lógica.
    - `and`: todas verdadeiras. `or`: pelo menos uma. `not`: inverte.

    🔗 **Ponte com o MBA:** regras de **qualidade de dados** e **validação** em Engenharia de Dados são condicionais aplicadas a milhares de registros.
    """)
    return n

def nb03():
    n = NB("🔁 Estruturas de repetição", "Contador, acumulador e o teste de mesa, volta a volta",
           refs=[("09 · Repetição", "09-repeticao")])
    n.secao("🧩 Atividade 1 · Contar registros do plantão com `while`", """
    **📍 Contexto.** No plantão, os registros de ocorrência são numerados em sequência. Queremos **contar** do primeiro ao último sem escrever uma linha para cada um.

    **📝 Algoritmo:**
    ```text
    numero = 1
    enquanto numero <= total:
        escreva("Registro", numero)
        numero = numero + 1
    ```
    As três partes da variável de controle: **início** (`numero = 1`), **condição** (`numero <= total`) e **atualização** (`numero = numero + 1`).
    """)
    n.code('''total = 5 #@param {type:"slider", min:0, max:12}

numero = 1                        # início
while numero <= total:            # condição
    print("Registro", numero)
    numero = numero + 1           # atualização
print("Fim. A variável de controle terminou valendo", numero)''')
    n.visual('''_p = []
_n = 1
while _n <= total:
    _p.append([_n, f"{_n} <= {total}", True, f"Registro {_n}"])
    _n = _n + 1
_p.append([_n, f"{_n} <= {total}", False, "sai do laço"])
ver_passos(["numero", "condição", "resultado", "o que acontece"], _p)''', "Teste de mesa automático")
    n.previsao("Com `total = 5`, com que valor `numero` termina?", "numero", "É o primeiro valor que torna a condição falsa: 6.")
    n.conferencia()
    n.md("**🧪 Experimentar:** mude o controle deslizante para `0`. Quantas voltas acontecem? (Um `while` pode não executar nenhuma vez.)")
    n.secao("🧩 Atividade 2 · Contador e acumulador: bens apreendidos", """
    **📍 Contexto.** No controle de bens apreendidos fictícios, cada lote tem uma quantidade de itens. Queremos saber **quantos lotes** (contador) e **quantos itens ao todo** (acumulador).

    | | Pergunta | Forma | Começa em |
    |---|---|---|---|
    | contador | quantos? | `lotes = lotes + 1` | 0 |
    | acumulador | quanto ao todo? | `itens = itens + quantidade` | 0 |
    """)
    n.code('''quantidades = [12, 5, 30, 8]      # itens de cada lote (fictício)

lotes = 0                          # contador
itens = 0                          # acumulador
for quantidade in quantidades:
    lotes = lotes + 1
    itens = itens + quantidade
    print("lote", lotes, "| quantidade =", quantidade, "| itens até aqui =", itens)

print("Lotes:", lotes, "| Itens:", itens, "| Média por lote:", itens / lotes)''')
    n.visual('''_l, _i, _p = 0, 0, []
for _q in quantidades:
    _l = _l + 1; _i = _i + _q
    _p.append([_l, _q, _l, _i])
ver_passos(["volta", "quantidade", "contador (lotes)", "acumulador (itens)"], _p)''', "Teste de mesa automático")
    n.previsao("Se a lista fosse `[10, 10, 10]`, qual seria o valor final de `itens`?", "sum([10, 10, 10])", "Três voltas somando 10.")
    n.code('''itens = 0
for quantidade in [10, 10, 10]:
    itens = itens + quantidade
print(itens)''')
    n.conferencia()
    n.secao("🧩 Atividade 3 · `for` com `range()`: diligências numeradas", """
    **📍 Contexto.** Uma equipe de investigação fictícia planeja `n` diligências numeradas. `range(1, n + 1)` gera os números de 1 até n (**o fim não entra**).

    | Português estruturado | Python |
    |---|---|
    | `para i em intervalo(1, n + 1):` | `for i in range(1, n + 1):` |
    """)
    n.code('''n = 4 #@param {type:"slider", min:1, max:10}

for i in range(1, n + 1):
    print(f"DIL-{i:02d}: registrada")
print("range(1, n + 1) gerou:", list(range(1, n + 1)))''')
    n.md("> 💡 `f\"DIL-{i:02d}\"` é só uma forma de escrever o número com dois dígitos (`01`, `02`...). O foco aqui é a repetição.")
    n.secao("🧩 Atividade 4 · `contador += 1`: um atalho", """
    `contador += 1` é um atalho para `contador = contador + 1`. Os dois fazem **exatamente** a mesma coisa.
    """)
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
    n.md("Cada item da lista é uma **tupla** `(horário, local)`, e o `for` a **desempacota** em duas variáveis. Esse padrão volta no notebook 05 e no [Caso Rio Morto](caso-rio-morto).")
    n.secao("⚠️ Repetição sem fim", """
    Se a **atualização** for esquecida, a condição nunca fica falsa e o programa não para. No Colab, interrompa com o botão ⏹️ da célula; no terminal, com `Ctrl+C`. Por isso a célula abaixo foi escrita com **segurança**: ela para sozinha após 5 voltas para mostrar o problema.
    """)
    n.code('''numero = 1
voltas = 0
while numero <= 3:
    print("numero =", numero, "(a atualização foi esquecida)")
    voltas = voltas + 1
    if voltas == 5:          # freio de segurança só para a demonstração
        print("... parou à força: sem atualização, o laço não terminaria.")
        break''')
    n.construir("""
    A equipe registrou as horas de cada diligência: `horas = [2, 3, 1, 4, 2]`. Usando `for` e um **acumulador**, calcule o total de horas e guarde em `resultado`.
    """, '''horas = [2, 3, 1, 4, 2]
resultado = None   # 🛠️ crie um acumulador, percorra a lista com for e guarde o total aqui
print(resultado)''', "sum([2, 3, 1, 4, 2])", "Comece com total = 0 e some cada valor dentro do for.")
    n.secao("📌 Resumo visual", """
    - `while condição:` repete **enquanto** a condição for verdadeira (quando não se sabe quantas voltas).
    - `for x in ...:` percorre uma sequência; `range(início, fim)` **não inclui** o fim.
    - **Contador** soma 1; **acumulador** soma o valor; juntos dão a **média**.

    🔗 **Ponte com o MBA:** processar dados em lote (**ETL**, Engenharia de Dados) é, no fundo, repetir a mesma regra para cada registro.
    """)
    return n

def nb04():
    n = NB("🗄️ Listas", "Vários valores em ordem, em uma única variável",
           refs=[("10 · Listas", "10-listas")])
    n.secao("🧩 Atividade 1 · A lista de registros do plantão", """
    **📍 Contexto.** Durante o plantão fictício, os números dos registros de ocorrência são guardados **em ordem**.

    **🧠 Raciocínio.** Uma variável para cada registro não escala. Uma **lista** guarda todos, e cada um tem uma **posição** (índice), a partir de **0**.
    """)
    n.code('''registros = ["RO-101", "RO-102", "RO-103", "RO-104", "RO-105"]

print(registros)
print("Primeiro:", registros[0])
print("Terceiro:", registros[2])
print("Último:", registros[-1])
print("Quantos:", len(registros))''')
    n.visual('ver_lista(registros, "registros")')
    n.md("**🧪 Experimentar:** escolha uma posição no controle e veja qual registro ela aponta.")
    n.code('''posicao = 2 #@param {type:"slider", min:-5, max:4}
print("registros[", posicao, "] =", registros[posicao])''')
    n.visual('ver_lista(registros, "registros", destaque=posicao)', "Posição destacada")
    n.previsao("Qual é o resultado de `registros[1]`?", "registros[1]", "O índice 1 é a SEGUNDA posição.")
    n.conferencia()
    n.secao("🧩 Atividade 2 · Incluir, alterar e remover: documentos de um procedimento", """
    **📍 Contexto.** No cartório, a lista de documentos de um inquérito fictício muda: documentos são **juntados**, **retificados** e, se juntados por engano, **desentranhados**.

    | Operação | Python | Efeito |
    |---|---|---|
    | incluir no fim | `docs.append("x")` | a lista cresce |
    | consultar | `docs[i]`, `"x" in docs` | não muda a lista |
    | alterar | `docs[i] = "y"` | troca o valor da posição |
    | remover pelo valor | `docs.remove("x")` | tira a primeira ocorrência |
    | remover pela posição | `docs.pop(i)` | tira e devolve o valor |
    """)
    n.code('''docs = ["Portaria", "Termo de declaração", "Ofício de requisição"]
print("Início:   ", docs)

docs.append("Relatório parcial")
print("append:   ", docs)

docs[1] = "Termo de declaração (retificado)"
print("alterar:  ", docs)

docs.remove("Ofício de requisição")
print("remove:   ", docs)

print("Existe 'Portaria'?", "Portaria" in docs)
print("Total de documentos:", len(docs))''')
    n.visual('ver_lista(docs, "docs (estado final)")')
    n.secao("🧩 Atividade 3 · Percorrer e conferir: materiais do almoxarifado", """
    **📍 Contexto.** Na logística, conferimos a lista de materiais de uma unidade fictícia e contamos os que estão **abaixo do mínimo**.
    """)
    n.code('''materiais = ["papel A4", "toner", "lacres", "envelopes", "pilhas"]
estoque   = [40, 2, 150, 8, 30]
minimo = 10 #@param {type:"slider", min:0, max:50}

abaixo = 0
for i in range(len(materiais)):
    if estoque[i] < minimo:
        print("Repor:", materiais[i], "(", estoque[i], ")")
        abaixo = abaixo + 1
print("Itens abaixo do mínimo:", abaixo)''')
    n.visual('ver_barras(dict(zip(materiais, estoque)), f"Estoque por material (mínimo = {minimo})", "unidades")', "Gráfico do estoque")
    n.previsao("Com `minimo = 10`, quantos itens estão abaixo do mínimo?", "abaixo", "toner (2) e envelopes (8).")
    n.conferencia()
    n.construir("""
    A lista abaixo traz a situação de requisições fictícias. Conte quantas estão `"pendente"` e guarde em `resultado`.
    """, '''situacoes = ["concluída", "pendente", "pendente", "concluída", "pendente", "em análise"]
resultado = None   # 🛠️ use um contador e um for com if
print(resultado)''', '["concluída", "pendente", "pendente", "concluída", "pendente", "em análise"].count("pendente")',
                "Comece com contador = 0 e some 1 quando a situação for 'pendente'.")
    n.secao("📌 Resumo visual", """
    - Lista: `[a, b, c]`, **ordem** e **índice** a partir de 0; `-1` é o último.
    - `append`, `remove`, `pop`, `len`, `in`; alterar com `lista[i] = valor`.
    - Posição inexistente gera `IndexError`.

    🔗 **Ponte com o MBA:** uma **coluna** de uma planilha é, na prática, uma lista de valores do mesmo tipo.
    """)
    return n

def nb05():
    n = NB("📇 Tuplas", "Registros fixos que não se desfazem",
           refs=[("11 · Tuplas", "11-tuplas")])
    n.secao("🧩 Atividade 1 · O registro de um bem apreendido", """
    **📍 Contexto.** No controle de bens apreendidos, o registro de entrada de um item fictício (lacre, data, setor de guarda) forma um **conjunto fixo**: uma vez registrado, não se altera; se houver correção, faz-se **novo registro**.

    **🧠 Raciocínio.** Para dados que andam juntos e não devem mudar, usamos uma **tupla**: valores entre parênteses.
    """)
    n.code('''entrada = ("LACRE-4471", "2026-03-15", "Depósito Fictício 2")

print(entrada)
print("Lacre:", entrada[0])
print("Tamanho:", len(entrada))

lacre, data, setor = entrada          # desempacotar
print("Data:", data, "| Setor:", setor)''')
    n.visual('ver_tupla(entrada, ["lacre", "data", "setor"], "entrada")')
    n.md("#### 💥 Tentar alterar (erro de propósito)")
    n.code('''entrada[2] = "Depósito Fictício 9"''', erro=True)
    n.md("A última linha diz `TypeError: 'tuple' object does not support item assignment`: a tupla é **imutável**. Isso protege o registro de alterações acidentais.")
    n.secao("🧩 Atividade 2 · Lista ou tupla?")
    n.visual('''ver_tabela(["", "lista [ ]", "tupla ( )"],
           [["ordem e índice", "sim", "sim"], ["len() e for", "sim", "sim"], ["append / alterar", "sim", "NÃO (imutável)"],
            ["uso típico", "coleção que cresce", "registro fixo"], ["exemplo", "documentos do inquérito", "(lacre, data, setor)"]], "Comparação")''')
    n.previsao("Qual estrutura você usaria para guardar **(prefixo da viatura, ano de fabricação)**, que não mudam? Responda `lista` ou `tupla`.", '"tupla"', "Dados fixos que formam um registro: tupla.")
    n.code('print("Pense: os valores mudam com o tempo? Vão crescer?")')
    n.conferencia()
    n.secao("🧩 Atividade 3 · Lista de tuplas: fichas da papiloscopia", """
    **📍 Contexto.** O setor de papiloscopia fictício registra, por dia, quantas fichas de identificação civil foram processadas. Cada linha é uma tupla `(dia, quantidade)`.
    """)
    n.code('''fichas = [
    ("seg", 34),
    ("ter", 41),
    ("qua", 29),
    ("qui", 47),
    ("sex", 38),
]

total = 0
maior_dia, maior_qtd = fichas[0]
for dia, qtd in fichas:
    total = total + qtd
    if qtd > maior_qtd:
        maior_dia = dia
        maior_qtd = qtd
    print(dia, "->", qtd)

print("Total na semana:", total)
print("Maior movimento:", maior_dia, "com", maior_qtd)''')
    n.visual('ver_barras(dict(fichas), "Fichas processadas por dia (fictício)", "fichas")', "Gráfico")
    n.previsao("Qual dia teve o **maior** movimento?", "maior_dia", "A variável maior_dia acompanha o maior valor visto até cada volta.")
    n.conferencia()
    n.construir("""
    Usando a mesma lista `fichas`, encontre o dia de **menor** movimento e guarde o **nome do dia** em `resultado`.
    """, '''fichas = [("seg", 34), ("ter", 41), ("qua", 29), ("qui", 47), ("sex", 38)]
resultado = None   # 🛠️ adapte o algoritmo do maior para o menor
print(resultado)''', '"qua"', "Comece com o primeiro par e troque quando encontrar uma quantidade menor.")
    n.secao("📌 Resumo visual", """
    - Tupla: `(a, b, c)`; índice e `len` funcionam; **não** se altera.
    - **Desempacotar:** `a, b, c = tupla`, com o mesmo número de variáveis e valores.
    - **Lista de tuplas** = tabela de registros; `for dia, qtd in lista:` desempacota cada linha.

    🔗 **Ponte com o MBA:** uma **linha** de uma tabela (um registro) com colunas fixas se parece muito com uma tupla.
    """)
    return n

NOTEBOOKS_A = {"00_boas_vindas": nb00, "01_variaveis_e_operadores": nb01, "02_condicionais": nb02,
               "03_repeticao": nb03, "04_listas": nb04, "05_tuplas": nb05}
