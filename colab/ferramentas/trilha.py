# Trilha única do laboratório virtual: o Caso Lago Feio, em 12 capítulos contínuos.
# Cada capítulo continua a história do anterior e ensina o conceito do módulo correspondente no GitHub.
import textwrap
from nb import NB, REPO, COLAB
from aprenda import A as APRENDA
from guia import COMO_USAR, O_QUE_E, bloco_relembre

GH = REPO + "/blob/main/"
CAPS = [
    ("00_a_historia_comeca", "A história começa", "o laboratório, os formulários e o caso", [("00", "00-boas-vindas"), ("01", "01-universo-computacional"), ("02", "02-ambiente-de-execucao")], "Todos os grupos"),
    ("01_a_ocorrencia", "A ocorrência", "variáveis, tipos e operadores", [("03", "03-variaveis-e-tipos"), ("04", "04-operadores")], "Delegacia e plantão"),
    ("02_as_primeiras_providencias", "As primeiras providências", "lógica e condicionais", [("05", "05-logica-e-condicionais")], "Delegacia e plantão"),
    ("03_o_atendimento_ao_local", "O atendimento ao local", "repetição: while, for, contador e acumulador", [("09", "09-repeticao")], "Criminalística · Papiloscopia · Medicina Legal"),
    ("04_os_primeiros_registros", "Os primeiros registros", "listas", [("10", "10-listas")], "Investigação"),
    ("05_a_linha_do_tempo", "A linha do tempo", "tuplas", [("11", "11-tuplas")], "Inteligência"),
    ("06_os_desdobramentos", "Os desdobramentos", "dicionários", [("12", "12-dicionarios")], "Operações"),
    ("07_flagrantes_e_dados_digitais", "Flagrantes e dados digitais", "estruturas combinadas", [("10", "10-listas"), ("11", "11-tuplas"), ("12", "12-dicionarios")], "Delegacia · Dados digitais"),
    ("08_revisando_os_registros", "Revisando os registros", "do português ao Python e mensagens de erro", [("13", "13-do-portugues-ao-python")], "Todos os grupos"),
    ("09_as_24_horas_da_delegacia", "As 24 horas da delegacia", "aplicações em todas as áreas", [("06", "06-aplicacoes-praticas"), ("09", "09-repeticao"), ("12", "12-dicionarios")], "Um grupo por área"),
    ("10_do_dado_ao_conhecimento", "Do dado ao conhecimento", "integração, desafio integrador e painel", [("07", "07-conexao-com-dados-e-ia"), ("08", "08-proximos-passos")], "Análise de dados e gestão, com todos"),
    ("11_cada_passo_uma_funcao", "Cada passo, uma função", "funções: def, return e testes com assert", [("14", "14-funcoes")], "Análise de dados e gestão"),
]
NOMES_MOD = {"00": "Boas-vindas", "01": "Universo computacional", "02": "Ambiente de execução", "03": "Variáveis e tipos", "04": "Operadores",
             "05": "Lógica e condicionais", "06": "Aplicações práticas", "07": "Dados e IA", "08": "Próximos passos", "09": "Repetição",
             "10": "Listas", "11": "Tuplas", "12": "Dicionários", "13": "Do português ao Python", "14": "Funções"}

AVISO = ("> ⚖️ **História inteiramente fictícia.** Lago Feio, o Prefeito X, as unidades, os identificadores e todos os dados foram **inventados**. "
         "Os programas **organizam, conferem, contam e comparam** registros: não indicam autoria, suspeição ou culpabilidade, não avaliam a validade jurídica de atos "
         "e não substituem análise pericial, investigativa ou jurídica.")

ATE_AQUI = [
    "",
    "Na quarta-feira, 14/10/2026, às 06:10, a Delegacia Fictícia de Lago Feio (DFLF) recebeu a comunicação: o **Prefeito X** foi encontrado sem vida na ciclovia da Avenida Beira-Lago. Abrimos o caso.",
    "O plantão registrou o **RO-0147/2026-DFLF** em variáveis com o tipo certo e calculou os primeiros intervalos de tempo.",
    "O plantão conferiu os campos mínimos e as requisições, e o **IP-0062/2026-DFLF** foi instaurado, com prazo acompanhado por condicionais.",
    "Equipes chegaram ao local, os vestígios foram numerados de VST-01 a VST-06 e as horas de trabalho foram somadas com repetição.",
    "A Investigação organizou numa **lista** os materiais encaminhados a exame e os documentos produzidos.",
    "A Inteligência montou a **linha do tempo** da agenda pública da véspera com tuplas, e os termos de declaração foram formalizados. Na sexta-feira, 16/10, um homem foi preso; o que ele declarou é um **registro**, não uma conclusão.",
    "A **Operação Serra Velha** gerou apreensões, consolidadas e conferidas com **dicionários**; os documentos do inquérito foram contados por categoria.",
    "Os autos de prisão em flagrante e os relatórios de dados digitais foram organizados como **listas de dicionários**.",
    "Todo o material foi **revisado**: algoritmos em português viraram Python e erros de registro foram lidos e corrigidos.",
    "Enquanto o caso avançava, a **rotina de 24 horas** da delegacia continuou, e cada área organizou os próprios registros.",
    "As equipes **integraram** todos os registros num relatório de situação com indicadores calculados, e o atualizaram quando novas informações chegaram.",
]

def _nav(i):
    p = []
    if i > 0:
        p.append(f"[← Cap. {i-1:02d}]({COLAB}colab/{CAPS[i-1][0]}.ipynb)")
    p.append(f"[📖 A história completa no GitHub]({GH}colab/README.md)")
    if i < len(CAPS) - 1:
        p.append(f"[Cap. {i+1:02d} →]({COLAB}colab/{CAPS[i+1][0]}.ipynb)")
    return " · ".join(p)

def cap(i, historia, problema):
    arq, titulo, conceito, mods, grupo = CAPS[i]
    n = NB(f"🕵️ Capítulo {i:02d} · {titulo}", f"Caso Lago Feio · {conceito}",
           refs=[(f"{m} · {NOMES_MOD[m]}", p) for m, p in mods])
    n.aprenda_de = lambda j: APRENDA[(i, j)]
    n.meta = {"i": i, "historia": textwrap.dedent(historia).strip(), "problema": problema}
    md = _nav(i) + "\n\n" + AVISO + "\n"
    if ATE_AQUI[i]:
        md += f"\n**📖 Até aqui:** {ATE_AQUI[i]}\n"
    md += f"\n## 🎬 Capítulo {i:02d} · {titulo}\n\n`👥 {grupo}` · `🐍 {conceito}`\n\n{n.meta['historia']}\n\n**❓ Problema:** {problema}"
    n.md(md)
    n.md(bloco_relembre(i))
    if i == 0:
        n.md("## 🧭 Como usar esta trilha\n\n" + COMO_USAR)
        n.md("## 🧭 O que é o quê\n\nCada elemento dos capítulos tem um papel. Volte a esta tabela sempre que encontrar um símbolo novo.\n\n" + O_QUE_E)
    return n

def fim(n, fatos, hipoteses, lacunas, ponte):
    i = n.meta["i"]
    n.meta.update(fatos=fatos, hipoteses=hipoteses, lacunas=lacunas, ponte=ponte)
    prox = f"**⏭️ No próximo capítulo:** {CAPS[i+1][1]} ({CAPS[i+1][2]})." if i < len(CAPS) - 1 else "**🏁 Fim da trilha.** A história não termina com a solução do caso: termina com você sabendo organizar, processar, relacionar e interpretar informações com Python."
    n.md(f"""---

## 🧾 O que os dados mostram e o que não mostram

| Registros documentados | Hipóteses (a verificar) | Lacunas |
|---|---|---|
| {fatos} | {hipoteses} | {lacunas} |

> Conclusões dependem de **avaliação profissional**. O programa organiza; quem interpreta são as equipes e as autoridades competentes.

**🔗 Ponte com o mundo dos dados:** {ponte}

{prox}

{_nav(i)}""")

# ======================================================================= 00
def c00():
    n = cap(0, """
    Quarta-feira, 14/10/2026, 06:10. A **Delegacia Fictícia de Lago Feio (DFLF)** recebe a comunicação de que o **Prefeito X**, do município fictício de **Lago Feio**, foi encontrado sem vida na ciclovia da **Avenida Beira-Lago**, logo no início da manhã, com indícios de morte violenta. A autoridade policial de plantão determina as providências iniciais; Criminalística, Papiloscopia e Medicina Legal são acionadas.

    Nos dias seguintes chegam documentos, depoimentos, vestígios, relatórios de inteligência e dados digitais. Uma operação gera apreensões e autos de prisão em flagrante, cuja eventual relação com a morte **permanece objeto de investigação**. Todas as equipes passam a ter a mesma necessidade: **organizar, conferir, processar e interpretar dados**. É aí que entra o Python.
    """, "Como acompanhar esta história no laboratório, sem instalar nada?")
    n.secao("🏫 Três ambientes, uma só história", """
    | Ambiente | Papel | O que você faz |
    |---|---|---|
    | **GitHub** | sala de aula | lê o conceito em cada módulo e a história completa |
    | **Google Colab** | laboratório virtual | executa, muda valores e observa, **sem instalar nada** |
    | **Ubuntu (WSL)** | laboratório de escrita | escreve e executa os próprios programas |

    Quem tem dificuldade com o terminal pode começar por aqui. Cada capítulo indica, no topo, o **módulo do GitHub** que explica o conceito usado.
    """)
    n.visual('ver_fluxo(["GitHub: compreender o conceito", "Colab: observar o comportamento", "Ubuntu: escrever e executar"], "Os três ambientes")', "Os três ambientes")
    n.secao("▶️ Primeira execução", "Clique na célula e pressione `Ctrl+Enter` (ou ▶️).")
    n.code('''print("Caso Lago Feio: laboratório pronto.")
print("Programar é transformar raciocínio em instruções.")''')
    n.secao("🧪 Formulários: valores que você muda sem digitar código", """
    Campos, listas e controles deslizantes aparecem à direita de algumas células. Mude e execute de novo: o código é o mesmo, o resultado muda. No terminal, isso seria `input()`.
    """)
    n.code('''unidade = "Delegacia Fictícia de Lago Feio (DFLF)" #@param ["Delegacia Fictícia de Lago Feio (DFLF)", "Seção Fictícia de Criminalística", "Posto Fictício de Medicina Legal"]
equipes_acionadas = 5 #@param {type:"slider", min:1, max:10}
local_preservado = True #@param {type:"boolean"}

print("Unidade:", unidade)
print("Equipes acionadas:", equipes_acionadas)
print("Local preservado?", local_preservado)''')
    n.visual('ver_variaveis("Nome → valor → tipo", unidade=unidade, equipes_acionadas=equipes_acionadas, local_preservado=local_preservado)')
    n.secao("🔮 O ciclo: Prever → Executar → Observar → Explicar → Modificar")
    n.previsao("Cinco equipes foram acionadas e três já chegaram. O que aparece na **última linha**?", "faltam", "Faltam = acionadas - chegaram.")
    n.code('''acionadas = 5
chegaram = 3
faltam = acionadas - chegaram
print("Acionadas:", acionadas)
print("Chegaram:", chegaram)
print(faltam)''', pagina=True)
    n.conferencia()
    n.md("**✏️ Modificar:** troque `chegaram = 3` por `chegaram = 5` e execute. O que muda?")
    linhas = "\n".join(f"| [{k:02d}]({COLAB}colab/{c[0]}.ipynb) | {c[1]} | {c[2]} | " + " · ".join(f"[{m}]({GH}{p}/README.md)" for m, p in c[3]) + f" | {c[4]} |" for k, c in enumerate(CAPS))
    n.secao("🗺️ A trilha", "| Cap. | Na história | Em Python | Módulo no GitHub | Grupo em destaque |\n|---|---|---|---|---|\n" + linhas)
    n.secao("👥 Trabalho em grupo (opcional)", """
    Todos trabalham sobre **a mesma** história. Cada grupo assume uma perspectiva (vale escolher uma diferente da sua carreira): Delegacia e plantão · Investigação · Inteligência · Operações · Criminalística · Medicina Legal · Papiloscopia · Dados digitais · Análise de dados e gestão. No capítulo 10, os resultados de todos são consolidados.
    """)
    fim(n, "comunicação às 06:10 de 14/10/2026; equipes acionadas", "nenhuma ainda", "praticamente tudo: o caso está começando",
        "dados não nascem prontos: eles são **produzidos** pelo trabalho das equipes, registro a registro.")
    return n

# ======================================================================= 01
def c01():
    n = cap(1, """
    O plantão abre o **RO-0147/2026-DFLF**. Há poucos dados: município, natureza inicial, quantidade de vítimas. A identificação formal ainda depende da Papiloscopia. A equipe também anota horários para calcular intervalos.
    """, "Como representar as primeiras informações em um programa, cada uma com o tipo certo?")
    n.secao("🧩 Atividade 1 · O registro inicial")
    n.previsao("Qual é o **tipo** de `vitimas`?", "type(vitimas).__name__", "Contagem de pessoas é número inteiro: int.")
    n.code('''registro = "RO-0147/2026-DFLF"
municipio = "Lago Feio"
natureza = "Homicídio"
vitimas = 1
identificacao_confirmada = False
investigacao_concluida = False

print(registro, "|", municipio, "|", natureza)
print("vítimas:", vitimas, "| identificação confirmada:", identificacao_confirmada)
print(type(registro))
print(type(vitimas))
print(type(identificacao_confirmada))''', pagina=True)
    n.conferencia()
    n.visual('ver_variaveis("Cada variável: nome → valor → tipo", registro=registro, municipio=municipio, natureza=natureza, vitimas=vitimas, identificacao_confirmada=identificacao_confirmada, investigacao_concluida=investigacao_concluida)', "Cartões de variáveis")
    n.code('''#@title 🧪 Experimentar: mude e veja o tipo acompanhar o valor
vitimas = 1 #@param {type:"number"}
identificacao_confirmada = False #@param {type:"boolean"}
natureza = "Homicídio" #@param ["Homicídio", "Morte a esclarecer"]
print(vitimas, type(vitimas).__name__, "|", identificacao_confirmada, type(identificacao_confirmada).__name__, "|", natureza, type(natureza).__name__)''')
    n.md("> 💡 Digite `1.0` em vítimas: o tipo vira `float`. Quantidade de pessoas é contagem, então o tipo adequado é `int`.")
    n.secao("🧩 Atividade 2 · Texto que parece número", """
    No terminal, tudo que vem de `input()` é **texto**. Aqui o formulário faz esse papel. Para fazer conta, é preciso **converter**.
    """)
    n.previsao('Qual é o tipo de `"37"` (com aspas)?', 'type("37").__name__', "Aspas fazem do valor um texto.")
    n.code('''equipes_digitado = "5" #@param {type:"string"}

print("Como texto:", equipes_digitado + "1")      # junta textos
if equipes_digitado.isdigit():                    # só algarismos? então dá para converter
    equipes = int(equipes_digitado)
    print("Como número:", equipes + 1)            # soma de verdade
else:
    print("'" + equipes_digitado + "' não é um número inteiro: int() daria ValueError.")''')
    n.conferencia()
    n.md("A célula abaixo junta texto com número **sem converter**. Execute e leia a última linha do erro.")
    n.code('''print("Equipes acionadas: " + 5)   # TypeError: texto + número''', erro=True)
    n.secao("🧩 Atividade 3 · Intervalos de tempo com operadores", """
    A comunicação chegou às **06:10** e a Criminalística chegou ao local às **07:40**. Para calcular o intervalo, convertemos tudo para minutos.

    | Operador | Significado | Exemplo |
    |---|---|---|
    | `+ - * /` | soma, subtração, multiplicação, divisão | `7 * 60 + 40` = 460 |
    | `//` | divisão inteira (quantas horas cheias) | `90 // 60` = 1 |
    | `%` | resto (minutos que sobram) | `90 % 60` = 30 |
    """)
    n.previsao("Quantos minutos **sobram** além da hora cheia? (`intervalo % 60`)", "intervalo % 60", "90 minutos = 1 hora e 30 minutos.")
    n.code('''comunicacao = 6 * 60 + 10      # 06:10 em minutos
chegada_pericia = 7 * 60 + 40  # 07:40 em minutos

intervalo = chegada_pericia - comunicacao
print("Intervalo:", intervalo, "minutos")
print("=", intervalo // 60, "hora(s) e", intervalo % 60, "minuto(s)")''', pagina=True)
    n.conferencia()
    n.code('''#@title 🧪 Experimentar: outro horário de chegada
hora = 7 #@param {type:"slider", min:7, max:11}
minuto = 40 #@param {type:"slider", min:0, max:59}
intervalo = (hora * 60 + minuto) - (6 * 60 + 10)
print(f"Chegada às {hora:02d}:{minuto:02d} -> {intervalo // 60} h {intervalo % 60} min depois da comunicação")''')
    n.secao("🧩 Atividade 4 · Comparar e combinar", """
    Comparações (`==`, `!=`, `>`, `<`, `>=`, `<=`) dão `True` ou `False`. `and`, `or` e `not` combinam esses resultados.
    """)
    n.code('''campos_preenchidos = 9
campos_obrigatorios = 12
local_preservado = True
pericia_acionada = True

print("Registro completo?", campos_preenchidos == campos_obrigatorios)
print("Falta algum campo?", campos_preenchidos < campos_obrigatorios)
print("Local preservado e perícia acionada?", local_preservado and pericia_acionada)
print("Identificação pendente?", not False)''', pagina=True)
    n.visual('ver_tabela(["A", "B", "A and B", "A or B", "not A"], [[a, b, a and b, a or b, not a] for a in (True, False) for b in (True, False)], "Tabela-verdade")')
    n.construir("Calcule o **percentual de campos preenchidos** do RO (9 de 12), com uma casa decimal, e guarde em `resultado`.",
                'campos_preenchidos = 9\ncampos_obrigatorios = 12\nresultado = None   # 🛠️ preenchidos / obrigatórios * 100, com round(..., 1)\nprint(resultado)',
                "75.0", "Divida, multiplique por 100 e use round(..., 1).")
    fim(n, "RO-0147/2026-DFLF; comunicação 06:10; perícia no local às 07:40; 9 de 12 campos", "—", "identificação formal; 3 campos do RO",
        "tipo errado é o erro de **qualidade de dados** mais comum: número guardado como texto não soma.")
    return n

# ======================================================================= 02
def c02():
    n = cap(2, """
    Antes de encaminhar o RO, o plantão confere campos mínimos e requisições. No mesmo dia é instaurado o **IP-0062/2026-DFLF**, e a Papiloscopia informa o andamento da identificação formal.
    """, "Que providências administrativas ainda faltam, a partir das condições registradas?")
    n.secao("🧩 Atividade 1 · O registro está completo?")
    n.code('''campos_preenchidos = 9 #@param {type:"slider", min:0, max:12}
campos_obrigatorios = 12

if campos_preenchidos == campos_obrigatorios:
    print("Registro completo: pode ser encaminhado")
else:
    print("Faltam", campos_obrigatorios - campos_preenchidos, "campo(s)")''', pagina=True)
    n.visual('ver_decisao("campos_preenchidos == campos_obrigatorios", campos_preenchidos == campos_obrigatorios, "encaminhar", "completar campos")')
    n.secao("🧩 Atividade 2 · Requisições: `or` e `not`")
    n.previsao("Com a requisição à Medicina Legal **ainda não enviada**, qual é a última linha?", "ultima", "Basta uma requisição faltar para o 'or' dar True.")
    n.code('''pericia_requisitada = True #@param {type:"boolean"}
ml_requisitada = False #@param {type:"boolean"}

if not pericia_requisitada or not ml_requisitada:
    ultima = "Requisições pendentes"
else:
    ultima = "Requisições enviadas"
print(ultima)''', pagina=True)
    n.conferencia()
    n.secao("🧩 Atividade 3 · Identificação formal: `if / elif / else`", """
    A situação **administrativa** da identificação depende do que já foi feito pela Papiloscopia. O programa só mostra a etapa; o confronto é trabalho pericial.
    """)
    n.code('''identificacao_confirmada = False #@param {type:"boolean"}
impressoes_coletadas = True #@param {type:"boolean"}

if identificacao_confirmada:
    etapa = "identificação concluída"
elif impressoes_coletadas:
    etapa = "aguardando confronto papiloscópico"
else:
    etapa = "requisitar coleta à Papiloscopia"
print("Etapa:", etapa)''', pagina=True)
    n.visual('ver_decisao("identificacao_confirmada?", identificacao_confirmada, "concluída", "testa a próxima condição (elif)")')
    n.secao("🧩 Atividade 4 · O prazo do inquérito", """
    Para o exercício, o prazo administrativo **fictício** do IP é de 30 dias. A gestão quer um aviso quando faltarem 5 dias ou menos.
    """)
    n.previsao("Com `dias_decorridos = 27`, qual mensagem aparece? Copie a frase.", '"Prazo próximo do fim."', "Faltam 3 dias: o primeiro teste é falso e o segundo, verdadeiro.")
    n.code('''dias_decorridos = 27 #@param {type:"slider", min:0, max:40}
prazo = 30

if dias_decorridos > prazo:
    mensagem = "Prazo excedido: registrar justificativa."
elif prazo - dias_decorridos <= 5:
    mensagem = "Prazo próximo do fim."
else:
    mensagem = "Dentro do prazo."
print(mensagem)''')
    n.conferencia()
    n.md("> 💡 A ordem dos testes importa: o Python executa **só o primeiro** bloco verdadeiro.")
    n.construir("A Medicina Legal já **realizou** o exame, mas o laudo **não foi emitido**. Guarde em `resultado` `\"concluída\"` (laudo emitido), `\"em andamento\"` (exame feito, laudo não) ou `\"aguardando\"` (demais casos).",
                'exame_realizado = True\nlaudo_emitido = False\nresultado = None   # 🛠️ if / elif / else\nprint(resultado)', '"em andamento"', "Teste primeiro laudo_emitido, depois exame_realizado.")
    fim(n, "IP-0062/2026-DFLF instaurado; requisição à ML pendente; impressões coletadas", "—", "confronto papiloscópico; laudo da ML",
        "regras `if` são **regras de validação**: todo sistema de registro tem dezenas delas na entrada de dados.")
    return n

# ======================================================================= 03
def c03():
    n = cap(3, """
    No local, as equipes chegam uma a uma. A Criminalística numera os vestígios, a Papiloscopia registra impressões e a Medicina Legal recebe a requisição. Ao final, a gestão quer saber **quantas horas de trabalho** foram empregadas.
    """, "Como repetir uma tarefa (conferir, numerar, somar) sem escrever a mesma linha várias vezes?")
    n.secao("🧩 Atividade 1 · `while`: conferir a chegada das equipes", "`while` repete **enquanto** a condição for verdadeira: aqui, enquanto nem todas as equipes chegaram.")
    n.previsao("Com 5 equipes acionadas, com que valor `chegaram` termina?", "chegaram", "O laço para quando chegaram < acionadas fica falso.")
    n.code('''acionadas = 5 #@param {type:"slider", min:1, max:8}
chegaram = 0
passos = []
while chegaram < acionadas:
    chegaram = chegaram + 1
    print("Chegou a equipe", chegaram)
    passos.append([chegaram, f"{chegaram} < {acionadas}?", chegaram < acionadas])
print("Todas as", acionadas, "equipes no local.")''', pagina=True)
    n.conferencia()
    n.visual('ver_passos(["volta", "teste depois da volta", "continua?"], passos)', "Teste de mesa")
    n.secao("🧩 Atividade 2 · `for` com `range`: numerar os vestígios")
    n.code('''quantidade = 6 #@param {type:"slider", min:1, max:12}
for i in range(1, quantidade + 1):
    print(f"VST-{i:02d}")''', pagina=True)
    n.md("> 💡 `range(1, 7)` vai de 1 a **6**: o fim não entra. `{i:02d}` escreve o número com dois dígitos.")
    n.secao("🧩 Atividade 3 · Contador e acumulador: horas no local", """
    Cada equipe registrou as horas trabalhadas no local. **Contador** soma 1 por caso; **acumulador** soma um valor. Os dois começam em zero **antes** do `for`.

    ```text
    equipes = 0
    horas = 0
    para h em horas_por_equipe:
        equipes = equipes + 1
        horas = horas + h
    ```
    """)
    n.previsao("Qual é o total de **horas**?", "horas", "3 + 2 + 4 + 1 + 2.")
    n.code('''horas_por_equipe = [3, 2, 4, 1, 2]   # Plantão, Criminalística, Papiloscopia, ML, apoio

equipes = 0
horas = 0
passos = []
for h in horas_por_equipe:
    equipes = equipes + 1
    horas = horas + h
    passos.append([equipes, h, horas])
print("Equipes:", equipes, "| horas:", horas)''', pagina=True)
    n.conferencia()
    n.visual('ver_passos(["volta (contador)", "h", "horas (acumulador)"], passos)', "Evolução do acumulador")
    n.secao("🧩 Atividade 4 · Repetição sem fim (com segurança)", "Se a condição **nunca** fica falsa, o `while` não para. Aqui há um freio (`break`) para a demonstração não travar o Colab.")
    n.code('''conferidos = 0
voltas = 0
while conferidos < 3:
    voltas = voltas + 1
    print("volta", voltas, "- esqueci de atualizar 'conferidos'")
    if voltas == 5:
        print("Freio de segurança: sem a atualização, o laço seria infinito.")
        break''')
    n.construir("A Criminalística registrou as horas de cada exame no local: `[2, 3, 1, 4, 2]`. Com `for` e um acumulador, guarde o total em `resultado`.",
                'horas_exames = [2, 3, 1, 4, 2]\nresultado = None   # 🛠️ total = 0; for ...; resultado = total\nprint(resultado)', "12", "Comece com total = 0 e some cada valor.")
    fim(n, "5 equipes no local; vestígios VST-01 a VST-06; 12 horas de trabalho", "a relevância de cada vestígio", "resultados dos exames",
        "contar e somar em laço é o núcleo de qualquer **indicador** de gestão.")
    return n

# ======================================================================= 04
def c04():
    n = cap(4, """
    Os materiais do local são encaminhados para exame, e a Investigação começa a acompanhar os documentos produzidos. Cada novo item precisa entrar **na mesma relação**, na ordem em que foi registrado.
    """, "Como guardar vários elementos relacionados em **uma única** variável?")
    n.secao("🧩 Atividade 1 · A relação de materiais")
    n.previsao("O que mostra `materiais[2]`?", "materiais[2]", "O índice começa em 0: posição 2 é o terceiro.")
    n.code('''materiais = ["Aparelho celular", "Documento", "Fragmento de tecido", "Amostra biológica", "Impressão papilar"]

print(materiais)
print(len(materiais), "materiais")
print(materiais[0])
print(materiais[2])
print(materiais[-1])''', pagina=True)
    n.conferencia()
    n.visual('ver_lista(materiais, "materiais", destaque=2)', "Lista: cartões numerados")
    n.code('''#@title 👆 Escolha uma posição
posicao = 1 #@param {type:"slider", min:-5, max:4}
print("materiais[", posicao, "] =", materiais[posicao])''')
    n.visual('ver_lista(materiais, "materiais", destaque=posicao)', "Posição escolhida")
    n.secao("🧩 Atividade 2 · Incluir, alterar, remover, procurar, percorrer")
    n.code('''materiais.append("Dispositivo de armazenamento")   # incluir no fim
materiais[1] = "Documento de identificação"         # alterar
print("Amostra biológica" in materiais)             # procurar
for material in materiais:                          # percorrer
    print("-", material)
print(len(materiais), "materiais")''', pagina=True)
    n.code('''#@title 🧪 Experimentar: atualizar a relação
novo_material = "Chave de veículo" #@param {type:"string"}
remover_ultimo = False #@param {type:"boolean"}
if novo_material != "" and novo_material not in materiais:
    materiais.append(novo_material)
if remover_ultimo:
    materiais.pop()
print(len(materiais), "materiais:", materiais)''')
    n.visual('ver_lista(materiais, "materiais (atualizada)")', "Lista atualizada")
    n.secao("🧩 Atividade 3 · Contar dentro da lista: requisições pendentes")
    n.previsao("Quantas requisições estão `\"pendente\"`?", "pendentes", "Contador + if dentro do for.")
    n.code('''situacao_requisicoes = ["concluída", "pendente", "pendente", "concluída", "pendente", "em análise"]
pendentes = 0
for s in situacao_requisicoes:
    if s == "pendente":
        pendentes = pendentes + 1
print("Pendentes:", pendentes, "de", len(situacao_requisicoes))''', pagina=True)
    n.conferencia()
    n.construir("Crie a lista `resultado` com os **documentos administrativos** do atendimento, nesta ordem, usando `append`: `\"Registro de ocorrência\"`, `\"Requisição de perícia\"`, `\"Requisição de exame\"`.",
                'resultado = None   # 🛠️ comece com [] e use resultado.append(...) três vezes\nprint(resultado)',
                '["Registro de ocorrência", "Requisição de perícia", "Requisição de exame"]', "Lista vazia primeiro; depois três append.")
    fim(n, "6 materiais encaminhados; 3 requisições pendentes", "—", "resultados dos exames",
        "uma lista é a forma mais simples de **coleção de dados**: a coluna de uma tabela, uma fila de trabalho.")
    return n

# ======================================================================= 05
def c05():
    n = cap(5, """
    A Inteligência organiza **registros temporais previamente documentados**: a **agenda pública** do Prefeito X na véspera, terça-feira, 13/10, divulgada pela Prefeitura Municipal fictícia. Os locais aparecem só como pontos simbólicos. Ao mesmo tempo, a Investigação formaliza os **termos de declaração**.

    Na sexta-feira, 16/10, dois dias depois do fato, um homem é preso. No **termo de interrogatório**, ele declara ter efetuado os disparos, alegando antigas desavenças, e a prisão preventiva é decretada pela autoridade judicial competente. Para o laboratório, isso entra como **registro documentado de uma declaração**: não dispensa laudos, confrontos e a avaliação das demais provas, e nenhum programa daqui conclui autoria.

    > Fonte fictícia e pública. Nada aqui envolve monitoramento de pessoas ou localização de aparelhos.
    """, "Como organizar registros fixos (horário e local andam juntos) em ordem cronológica?")
    n.secao("🧩 Atividade 1 · A agenda como lista de tuplas", """
    Cada registro é **fixo**: horário e local não podem se separar. Por isso, **tupla**. O conjunto pode crescer: **lista** de tuplas.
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
    print(contador, horario, local)''', pagina=True)
    n.conferencia()
    n.md("> 💡 `contador += 1` é o mesmo que `contador = contador + 1`. A cada volta, o `for` **desempacota** a tupla em `horario` e `local`.")
    n.code('''#@title 👣 Acompanhe cada volta do for
volta = 2 #@param {type:"slider", min:1, max:4}
horario, local = registros[volta - 1]
print("Volta", volta, "| tupla:", registros[volta - 1], "| horario =", horario, "| local =", local, "| contador =", volta)''')
    n.visual('''ver_tabela(["volta", "tupla", "horario", "local", "contador"], [[k + 1, registros[k], registros[k][0], registros[k][1], k + 1] for k in range(volta)], f"Estado até a volta {volta}", destaque=volta - 1)
ver_trajeto(registros, {"Ponto A": (1, 1), "Ponto B": (4, 3), "Ponto C": (7, 2), "Ponto D": (9, 5)}, "Esquema fictício da agenda (não indica presença de ninguém)")''', "Volta destacada e esquema")
    n.md("A célula abaixo tenta **alterar** uma tupla. Execute e leia o erro.")
    n.code('''registros[0][0] = "08:15"   # TypeError: tupla não aceita alteração''', erro=True)
    n.visual('ver_tabela(["", "lista", "tupla"], [["escrita", "[ ]", "( )"], ["pode mudar?", "sim", "não (registro fixo)"], ["aqui", "o conjunto da agenda", "cada par horário–local"]], "Lista × tupla")')
    n.secao("🧩 Atividade 2 · A linha do tempo até a comunicação")
    n.code('''linha_do_tempo = registros + [("19:00", "Ponto E")]   # último compromisso público conhecido
for horario, local in linha_do_tempo:
    print(horario, "| agenda pública |", local)
print("14/10 06:10 | comunicação à DFLF")''', pagina=True)
    n.visual('ver_linha_do_tempo([(h, l, "agenda pública 13/10") for h, l in linha_do_tempo] + [("06:10", "comunicação à DFLF (14/10)", "RO-0147")], "Linha do tempo (fictícia)")', "Linha do tempo")
    n.md("> ⚠️ A linha do tempo mostra **o que está documentado**. O intervalo entre o último compromisso e a comunicação é uma **lacuna**: os dados não dizem o que aconteceu nele.")
    n.secao("🧩 Atividade 3 · Os termos de declaração")
    n.previsao("Quantos termos foram formalizados em `15/10/2026`?", "em_15", "Conte as tuplas com a data na posição 1.")
    n.code('''depoimentos = [
    ("DEP-01", "14/10/2026", "T-01 testemunha"),
    ("DEP-02", "15/10/2026", "T-02 testemunha"),
    ("DEP-03", "15/10/2026", "T-03 familiar"),
    ("DEP-04", "16/10/2026", "T-04 assessor"),
]
em_15 = 0
for ident, data, condicao in depoimentos:
    print(ident, "|", data, "|", condicao)
    if data == "15/10/2026":
        em_15 += 1
print("Termos em 15/10:", em_15)''', pagina=True)
    n.conferencia()
    n.construir("Acrescente a uma cópia os registros `(\"16:45\", \"Ponto F\")` e `(\"07:10\", \"Ponto G\")` e guarde em `resultado` a lista **em ordem cronológica** (`sorted`).",
                'novos = list(registros)\n# 🛠️ novos.append(...) duas vezes\nresultado = None   # 🛠️ sorted(novos)\nprint(resultado)',
                '[("07:10", "Ponto G"), ("08:00", "Ponto A"), ("09:30", "Ponto B"), ("11:20", "Ponto C"), ("14:10", "Ponto D"), ("16:45", "Ponto F")]', "sorted() ordena as tuplas pelo horário.")
    fim(n, "agenda pública de 13/10 (08:00 a 19:00); 4 termos de declaração; termo de interrogatório de 16/10 (declaração do preso); prisão preventiva decretada", "a sequência do restante do dia; se a declaração se confirma diante de laudos e demais provas", "das 19:00 de 13/10 às 06:10 de 14/10; laudos ainda não concluídos",
        "ordenar eventos no tempo é a base da **análise temporal**; tuplas são **registros estruturados**.")
    return n

# ======================================================================= 06
def c06():
    n = cap(6, """
    Com mandados expedidos pela Justiça, a **Operação Serra Velha** resulta em apreensões. A delegacia consolida os quantitativos e confere o **auto de apreensão** com o **recebimento no depósito**. A Investigação, por sua vez, conta os documentos que já integram o inquérito.
    """, "Como guardar quantidades **com o nome** de cada categoria, somar, contar e comparar?")
    n.secao("🧩 Atividade 1 · As apreensões")
    n.code('''apreensoes = {
    "celulares": 8,
    "computadores": 2,
    "porcoes": 35,
    "documentos": 12,
    "dispositivos": 3,
}
print(apreensoes["celulares"])
print(apreensoes.keys())
print(apreensoes.values())
for material, quantidade in apreensoes.items():
    print(material, quantidade, type(quantidade).__name__)''', pagina=True)
    n.visual('ver_dicionario(apreensoes, "apreensoes")', "Chave → valor")
    n.previsao("Qual é o **total** de unidades?", "total", "8 + 2 + 35 + 12 + 3.")
    n.code('''total = 0
for quantidade in apreensoes.values():
    total += quantidade
print(total)''', pagina=True)
    n.conferencia()
    n.md("> 📏 O total é só a **soma de unidades** de categorias diferentes: não representa massa, valor econômico nem gravidade.")
    n.code('''#@title 🧪 Atualização dos materiais registrados
celulares = 8 #@param {type:"slider", min:0, max:50}
computadores = 2 #@param {type:"slider", min:0, max:20}
documentos_apreendidos = 12 #@param {type:"slider", min:0, max:100}
apreensoes["celulares"] = celulares
apreensoes["computadores"] = computadores
apreensoes["documentos"] = documentos_apreendidos
total = 0
for quantidade in apreensoes.values():
    total += quantidade
print("Total de unidades contabilizadas:", total)''')
    n.visual('ver_indicadores(apreensoes, "Quantitativos")\nver_barras(apreensoes, "Apreensões da Operação Serra Velha (fictícia)", "unidades")', "Indicadores")
    n.secao("🧩 Atividade 2 · Contar documentos por categoria", """
    ```text
    contagem = {}
    para documento em documentos:
        se documento em contagem: contagem[documento] = contagem[documento] + 1
        senão: contagem[documento] = 1
    ```
    """)
    n.previsao("Quantos **depoimentos**?", 'contagem["Depoimento"]', "Conte 'Depoimento' na lista.")
    n.code('''documentos = ["Depoimento", "Relatório", "Depoimento", "Laudo", "Relatório", "Depoimento", "Laudo"]
contagem = {}
for documento in documentos:
    if documento in contagem:
        contagem[documento] += 1
    else:
        contagem[documento] = 1
    print("leu", documento, "->", contagem)''', pagina=True)
    n.conferencia()
    n.visual('ver_barras(contagem, "Documentos do IP-0062/2026-DFLF por categoria", "documentos")', "Gráfico")
    n.secao("🧩 Atividade 3 · Conferir o auto com o depósito", """
    Cada categoria foi lacrada (`LC-1001` a `LC-1005`). O depósito registrou o que recebeu. Comparar os dois dicionários mostra o que **confere**, o que **diverge** e o que **falta**.
    """)
    n.previsao("Quantos lacres **conferem**?", "len(conferem)", "Presentes nas duas fontes com a mesma quantidade.")
    n.code('''auto = {"LC-1001": 8, "LC-1002": 2, "LC-1003": 35, "LC-1004": 12, "LC-1005": 3}
deposito = {"LC-1001": 8, "LC-1002": 2, "LC-1003": 35, "LC-1004": 11, "LC-1006": 1}

conferem, divergentes, so_no_auto, so_no_deposito = [], [], [], []
for lacre in auto:
    if lacre in deposito:
        if auto[lacre] == deposito[lacre]:
            conferem.append(lacre)
        else:
            divergentes.append(lacre)
    else:
        so_no_auto.append(lacre)
for lacre in deposito:
    if lacre not in auto:
        so_no_deposito.append(lacre)

print("Conferem:", conferem)
print("Quantidade divergente:", divergentes)
print("Só no auto:", so_no_auto)
print("Só no depósito:", so_no_deposito)''', pagina=True)
    n.conferencia()
    n.visual('ver_tabela(["lacre", "auto", "depósito"], [[l, auto.get(l, "—"), deposito.get(l, "—")] for l in sorted(set(auto) | set(deposito))], "As duas relações lado a lado")')
    n.md("> 🔎 As diferenças viram **perguntas de conferência documental** (por que LC-1004 tem 12 no auto e 11 no depósito? de onde veio LC-1006?). O programa aponta; quem esclarece é a equipe.")
    n.construir("Numa **cópia** de `apreensoes`, inclua `\"veiculos\"` com 1 unidade e guarde em `resultado` o novo total.",
                'copia = dict(apreensoes)\n# 🛠️ inclua a chave e some com um acumulador\nresultado = None\nprint(resultado)', "sum(apreensoes.values()) + 1", "copia['veiculos'] = 1; depois some copia.values().")
    fim(n, "60 unidades em 5 categorias; 7 documentos; 3 lacres conferem", "a relação das apreensões com a morte", "LC-1004 e LC-1005 no depósito; origem do LC-1006",
        "contar e somar por chave é o *group by* do SQL e dos painéis de **BI**; comparar duas fontes é um *join*.")
    return n

# ======================================================================= 07
def c07():
    n = cap(7, """
    A operação levou a três **autos de prisão em flagrante**, cuja relação com a morte ainda é investigada. O plantão acompanha a documentação de cada auto. Em paralelo, aparelhos apreendidos passam por **exames autorizados judicialmente**, e os relatórios técnicos chegam com quantitativos e uma tabela de eventos. Aqui, tudo é **sintético**: não há extração, consulta a perfis ou acesso a aparelhos.
    """, "Como representar conjuntos de registros com vários campos, filtrar e consolidar?")
    n.secao("🧩 Atividade 1 · Os flagrantes: lista de dicionários", """
    Cada auto é um **dicionário** (campos com nome); o conjunto é uma **lista**. Lista → conjunto de registros · dicionário → um registro · chave → nome do campo · valor → a informação.
    """)
    n.previsao("Qual é o total de documentos **pendentes**?", "total_pendencias", "0 + 2 + 1.")
    n.code('''flagrantes = [
    {"id": "APF-0031/2026", "documentos_recebidos": 8, "documentos_pendentes": 0},
    {"id": "APF-0032/2026", "documentos_recebidos": 6, "documentos_pendentes": 2},
    {"id": "APF-0033/2026", "documentos_recebidos": 7, "documentos_pendentes": 1},
]
total_pendencias = 0
for flagrante in flagrantes:
    if flagrante["documentos_pendentes"] > 0:
        print(flagrante["id"], "->", flagrante["documentos_pendentes"], "pendente(s)")
    total_pendencias += flagrante["documentos_pendentes"]
print("Total de pendências:", total_pendencias)''', pagina=True)
    n.conferencia()
    n.code('''#@title 🔎 Filtro
filtro = "Todos" #@param ["Todos", "Sem pendências cadastradas", "Com pendências cadastradas"]
selecionados = []
for f in flagrantes:
    if filtro == "Todos":
        selecionados.append(f)
    elif filtro == "Sem pendências cadastradas" and f["documentos_pendentes"] == 0:
        selecionados.append(f)
    elif filtro == "Com pendências cadastradas" and f["documentos_pendentes"] > 0:
        selecionados.append(f)
print(len(selecionados), "registro(s)")''')
    n.visual('ver_tabela(["id", "recebidos", "pendentes"], [[f["id"], f["documentos_recebidos"], f["documentos_pendentes"]] for f in selecionados], f"Filtro: {filtro}")', "Tabela filtrada")
    n.md("> ⚖️ Ausência de pendência **administrativa** não diz nada sobre a **validade jurídica** da prisão.")
    n.secao("🧩 Atividade 2 · A mesma tabela, quatro representações")
    n.code('''como_listas = [["APF-0031/2026", 8, 0], ["APF-0032/2026", 6, 2], ["APF-0033/2026", 7, 1]]
como_tuplas = [("APF-0031/2026", 8, 0), ("APF-0032/2026", 6, 2), ("APF-0033/2026", 7, 1)]
como_colunas = {"id": ["APF-0031/2026", "APF-0032/2026", "APF-0033/2026"], "pendentes": [0, 2, 1]}

print("Pendentes do 2º auto:")
print("  lista de listas:      ", como_listas[1][2])
print("  lista de tuplas:      ", como_tuplas[1][2])
print("  lista de dicionários: ", flagrantes[1]["documentos_pendentes"])
print("  dicionário de listas: ", como_colunas["pendentes"][1])''', pagina=True)
    n.visual('''ver_tabela(["forma", "acesso", "vantagem", "cuidado"],
           [["lista de listas", "t[1][2]", "simples, pode mudar", "decorar a posição das colunas"], ["lista de tuplas", "t[1][2]", "registro fixo", "não altera"],
            ["lista de dicionários", 't[1]["documentos_pendentes"]', "campos com nome", "mais texto"], ["dicionário de listas", 'd["pendentes"][1]', "cálculo por coluna", "listas do mesmo tamanho"]], "Quatro representações")''')
    n.secao("🧩 Atividade 3 · Consolidar os relatórios de dados digitais")
    n.previsao("Qual é o total de **mensagens**?", "total_mensagens", "320 + 580 + 210.")
    n.code('''dados_digitais = [
    {"dispositivo": "CEL-001", "mensagens": 320, "imagens": 85, "videos": 12},
    {"dispositivo": "CEL-002", "mensagens": 580, "imagens": 140, "videos": 28},
    {"dispositivo": "CEL-003", "mensagens": 210, "imagens": 65, "videos": 7},
]
total_mensagens = 0
total_imagens = 0
total_videos = 0
for dispositivo in dados_digitais:
    total_mensagens += dispositivo["mensagens"]
    total_imagens += dispositivo["imagens"]
    total_videos += dispositivo["videos"]
print("Mensagens:", total_mensagens)
print("Imagens:", total_imagens)
print("Vídeos:", total_videos)''', pagina=True)
    n.conferencia()
    n.visual('''for d in dados_digitais:
    ver_cartao(d["dispositivo"] + " (sintético)", {"mensagens": d["mensagens"], "imagens": d["imagens"], "vídeos": d["videos"]})
ver_barras({d["dispositivo"]: d["mensagens"] for d in dados_digitais}, "Mensagens por dispositivo", "mensagens")''', "Cartões e gráfico")
    n.code('''redes_sociais = [
    {"id": "RS-001", "categoria": "Publicação", "documentado": True},
    {"id": "RS-002", "categoria": "Imagem", "documentado": True},
    {"id": "RS-003", "categoria": "Vídeo", "documentado": False},
]
for registro in redes_sociais:
    if registro["documentado"]:
        print(registro["id"], registro["categoria"])''', pagina=True)
    n.md("> 🧠 Mais de mil mensagens **não** significam mais informação relevante. Quantidade é volume; relevância depende de **análise profissional e de contexto**.")
    n.secao("🧩 Atividade 4 · A tabela de eventos do relatório e a agenda", """
    O relatório do **CEL-001** traz uma tabela sintética de eventos de 13/10, com contatos codificados. Vamos contar por contato, ordenar no tempo e comparar horários com a agenda pública do capítulo 05.
    """)
    n.code('''eventos = [
    ("21:05", "mensagem enviada", "C-07"), ("18:40", "chamada recebida", "C-02"),
    ("22:10", "chamada recebida", "C-07"), ("19:00", "mensagem recebida", "C-11"),
    ("22:31", "chamada efetuada", "C-02"), ("20:20", "mensagem recebida", "C-07"),
]
por_contato = {}
for hora, tipo_evento, contato in eventos:
    por_contato[contato] = por_contato.get(contato, 0) + 1
print("Eventos por contato:", por_contato)

for hora, tipo_evento, contato in sorted(eventos):
    print(hora, "|", tipo_evento, "|", contato)

agenda = ["08:00", "09:30", "11:20", "14:10", "19:00"]
for hora, tipo_evento, contato in eventos:
    if hora in agenda:
        print("Mesmo horário na agenda e no relatório:", hora, "-> marcar para revisão humana")''', pagina=True)
    n.visual('ver_linha_do_tempo([(h, t, c) for h, t, c in sorted(eventos)], "Eventos do relatório (13/10), em ordem")', "Linha do tempo")
    n.md("> ⚠️ **Coincidência entre registros não comprova autoria, presença ou culpabilidade.** Contar eventos mostra frequência, não significado.")
    n.construir("Acrescente a uma cópia o dispositivo `{\"dispositivo\": \"CEL-004\", \"mensagens\": 150, \"imagens\": 40, \"videos\": 5}` e guarde em `resultado` a tupla `(mensagens, imagens, videos)` recalculada.",
                'copia = list(dados_digitais)\n# 🛠️ inclua o CEL-004 e acumule os três totais\nresultado = None\nprint(resultado)', "(1260, 330, 52)", "Três acumuladores, como acima.")
    fim(n, "3 autos (3 pendências documentais); 1110 mensagens, 290 imagens, 47 vídeos em relatórios", "o contexto dos contatos e eventos", "identificação dos contatos; conteúdo das comunicações",
        "lista de dicionários é o formato **JSON** que sistemas trocam; o dicionário de listas é como as **tabelas** de ferramentas de dados guardam colunas.")
    return n

# ======================================================================= 08
def c08():
    n = cap(8, """
    Antes da reunião de integração, a equipe **revisa** os procedimentos: algoritmos escritos em português estruturado precisam virar Python, e alguns registros digitados geram **mensagens de erro**.
    """, "Como traduzir um algoritmo para Python e ler um erro para corrigi-lo?")
    n.secao("🧩 Atividade 1 · A troca de palavras", """
    | Português estruturado | Python |
    |---|---|
    | `escreva(...)` · `leia()` | `print(...)` · `input()` |
    | `inteiro(x)`, `real(x)`, `texto(x)`, `tipo(x)` | `int(x)`, `float(x)`, `str(x)`, `type(x)` |
    | `Verdadeiro`, `Falso` · `e`, `ou`, `não` | `True`, `False` · `and`, `or`, `not` |
    | `se`, `senão se`, `senão` · `enquanto` | `if`, `elif`, `else` · `while` |
    | `para i em intervalo(1, 6):` | `for i in range(1, 6):` |
    | `tamanho(lista)`, `lista.adicionar(x)` | `len(lista)`, `lista.append(x)` |
    | `para nome, valor em ficha.itens():` | `for nome, valor in ficha.items():` |
    | `[ ]`, `( )`, `{ }`, operadores, dois-pontos, recuo | **os mesmos** |
    """)
    n.secao("🧩 Atividade 2 · Lado a lado: pendências dos flagrantes", """
    ```text
    total = 0
    para flagrante em flagrantes:
        se flagrante["documentos_pendentes"] > 0:
            escreva(flagrante["id"])
        total = total + flagrante["documentos_pendentes"]
    escreva("Total:", total)
    ```
    """)
    n.code('''flagrantes = [
    {"id": "APF-0031/2026", "documentos_pendentes": 0},
    {"id": "APF-0032/2026", "documentos_pendentes": 2},
    {"id": "APF-0033/2026", "documentos_pendentes": 1},
]
total = 0
for flagrante in flagrantes:
    if flagrante["documentos_pendentes"] > 0:
        print(flagrante["id"])
    total = total + flagrante["documentos_pendentes"]
print("Total:", total)''', pagina=True)
    n.code('''#@title 🎯 Quiz: qual é a palavra em Python? { display-mode: "form" }
escreva = "escolha" #@param ["escolha", "print", "write", "echo"]
senao_se = "escolha" #@param ["escolha", "else if", "elif", "elseif"]
adicionar = "escolha" #@param ["escolha", "add", "append", "insert"]
itens = "escolha" #@param ["escolha", "items", "itens", "values"]
_gab = {"escreva": "print", "senão se": "elif", "adicionar": "append", "itens()": "items"}
for _p, _r in zip(_gab, [escreva, senao_se, adicionar, itens]):
    if _r == "escolha":
        print(_p, "→ escolha uma opção")
    else:
        conferir(_r, _gab[_p], f"'{_p}' vira '{_gab[_p]}'.")''', form=True)
    n.secao("🩺 Atividade 3 · Erros nos registros", "Cada célula tem **um erro de propósito**. Preveja o tipo; depois leia a **última linha**.")
    n.code('''total_pendencias = 3
print(Total_pendencias)        # NameError: maiúscula importa''', erro=True)
    n.code('''materiais = ["Aparelho celular", "Documento", "Fragmento de tecido", "Amostra biológica", "Impressão papilar", "Dispositivo de armazenamento"]
print(materiais[6])            # IndexError: o último índice é 5''', erro=True)
    n.code('''flagrante = {"id": "APF-0031/2026", "documentos_pendentes": 0}
print(flagrante["situacao"])   # KeyError: o campo não existe''', erro=True)
    n.code('''laudos_recebidos = 0
concluidos = 0
print(concluidos / laudos_recebidos * 100)   # ZeroDivisionError''', erro=True)
    n.visual('''ver_tabela(["última linha começa com", "causa típica", "correção"],
           [["NameError", "nome digitado diferente", "conferir o nome exato"], ["SyntaxError", "faltou : ou parêntese", "completar a escrita"],
            ["IndentationError", "recuo errado", "4 espaços no bloco"], ["TypeError", "tipos que não combinam", "converter com int()/str()"],
            ["ValueError", "valor não converte", "conferir o que foi digitado"], ["IndexError", "posição fora da lista", "usar len() - 1"],
            ["KeyError", "campo inexistente", "in ou get()"], ["ZeroDivisionError", "divisão por zero", "testar antes de dividir"]], "Guia rápido de erros")''')
    n.previsao("No código `int(\"doze\")`, qual é o **tipo** do erro?", '"ValueError"', "O texto 'doze' não vira número inteiro.")
    n.code('''try:
    int("doze")
except ValueError as erro:
    print("ValueError:", erro)''')
    n.conferencia()
    n.construir("""
    Traduza e guarde em `resultado` quantos dispositivos têm **mais de 300 mensagens**:
    ```text
    acima = 0
    para d em dados_digitais:
        se d["mensagens"] > 300:
            acima = acima + 1
    ```
    """, '''dados_digitais = [{"dispositivo": "CEL-001", "mensagens": 320}, {"dispositivo": "CEL-002", "mensagens": 580}, {"dispositivo": "CEL-003", "mensagens": 210}]
resultado = None   # 🛠️ traduza; no fim, resultado = acima
print(resultado)''', "2", "320 e 580 passam de 300.")
    fim(n, "algoritmos traduzidos; 4 tipos de erro reconhecidos", "—", "—",
        "ler mensagens de erro é a primeira habilidade de quem trabalha com **dados reais**, que sempre chegam com falhas.")
    return n

# ======================================================================= 09
def c09():
    n = cap(9, """
    Sexta-feira, 23/10/2026. Enquanto o IP-0062/2026-DFLF avança, a **rotina** da delegacia não para: plantão, cartório, investigação, operações, perícia e gestão produzem registros nas **24 horas**. Na mesma noite, o laudo papiloscópico **LAU-PAP-02** confirma formalmente a identificação do Prefeito X. Cada grupo organiza a parte da sua área.
    """, "Como cada área transforma os próprios registros em informação útil?")
    n.code('''registros = [
    {"hora": "00:40", "setor": "Plantão",  "tipo": "RO",        "natureza": "furto",                "pendente": False},
    {"hora": "02:15", "setor": "Plantão",  "tipo": "RO",        "natureza": "perda de documento",   "pendente": False},
    {"hora": "03:50", "setor": "Cartório", "tipo": "APF",       "natureza": "furto",                "pendente": True},
    {"hora": "06:10", "setor": "Plantão",  "tipo": "RO",        "natureza": "estelionato",          "pendente": False},
    {"hora": "08:30", "setor": "SI",       "tipo": "requisição","natureza": "exame de local",       "pendente": True},
    {"hora": "09:05", "setor": "Plantão",  "tipo": "RO",        "natureza": "furto",                "pendente": False},
    {"hora": "10:20", "setor": "Cartório", "tipo": "documento", "natureza": "juntada ao IP-0062",   "pendente": False},
    {"hora": "11:45", "setor": "OP",       "tipo": "operação",  "natureza": "cumprimento de mandados", "pendente": False},
    {"hora": "13:00", "setor": "CRIM",     "tipo": "laudo",     "natureza": "LAU-CRIM-08 em andamento", "pendente": True},
    {"hora": "14:35", "setor": "Plantão",  "tipo": "RO",        "natureza": "dano",                 "pendente": False},
    {"hora": "16:40", "setor": "GES",      "tipo": "documento", "natureza": "relatório de situação","pendente": False},
    {"hora": "18:05", "setor": "Plantão",  "tipo": "RO",        "natureza": "furto",                "pendente": True},
    {"hora": "21:15", "setor": "PAP",      "tipo": "laudo",     "natureza": "LAU-PAP-02 concluído", "pendente": False},
    {"hora": "23:20", "setor": "Plantão",  "tipo": "RO",        "natureza": "estelionato",          "pendente": False},
]
print("Registros nas 24 horas:", len(registros))''', pagina=True)
    n.visual('ver_linha_do_tempo([(r["hora"], r["tipo"] + " · " + r["natureza"], r["setor"]) for r in registros], "As 24 horas da DFLF (fictício)")', "Linha do tempo")
    n.secao("🏢 Delegacia e plantão · Registros de ocorrência por natureza")
    n.previsao("Quantos registros do tipo `RO`?", "total_ro", "Conte os registros com tipo 'RO'.")
    n.code('''total_ro = 0
por_natureza = {}
for r in registros:
    if r["tipo"] == "RO":
        total_ro = total_ro + 1
        por_natureza[r["natureza"]] = por_natureza.get(r["natureza"], 0) + 1
print("ROs:", total_ro, "|", por_natureza)''', pagina=True)
    n.conferencia()
    n.visual('ver_barras(por_natureza, "ROs por natureza", "registros")', "Gráfico")
    n.secao("📊 Gestão · Pendências e indicador do dia")
    n.previsao("Qual é o percentual de pendências (uma casa decimal, sem %)?", "percentual", "Pendentes / total * 100.")
    n.code('''pendentes = 0
for r in registros:
    if r["pendente"]:
        pendentes = pendentes + 1
percentual = round(pendentes / len(registros) * 100, 1)
print("Pendências:", pendentes, "de", len(registros), f"({percentual} %)")''', pagina=True)
    n.conferencia()
    n.code('''#@title 🔎 Registros por setor
setor = "Plantão" #@param ["Plantão", "Cartório", "SI", "OP", "CRIM", "PAP", "GES"]
for r in registros:
    if r["setor"] == setor:
        print(r["hora"], r["tipo"], "-", r["natureza"])''')
    n.secao("🔬 Criminalística · Fila de laudos e prazos")
    n.code('''laudos_crim = [("LAU-CRIM-07", 3), ("LAU-CRIM-08", 9), ("LAU-CRIM-09", 11), ("LAU-CRIM-10", 6)]   # (laudo, dias na fila)
prazo = 10 #@param {type:"slider", min:1, max:15}
for laudo, dias in laudos_crim:
    if dias > prazo:
        situacao = "prazo excedido"
    elif dias >= prazo - 2:
        situacao = "próximo do prazo"
    else:
        situacao = "no prazo"
    print(laudo, "|", dias, "dias |", situacao)''', pagina=True)
    n.secao("🩺 Medicina Legal · Requisições recebidas × concluídas")
    n.code('''recebidas = {"seg": 14, "ter": 11, "qua": 16, "qui": 12, "sex": 15}
concluidas = {"seg": 12, "ter": 11, "qua": 13, "qui": 12, "sex": 10}
total_r, total_c = 0, 0
for dia in recebidas:
    total_r += recebidas[dia]
    total_c += concluidas[dia]
print("Taxa de conclusão na semana:", round(total_c / total_r * 100, 1), "%")''', pagina=True)
    n.secao("🖐️ Papiloscopia · Identificações por posto")
    n.code('''postos = [("Posto 1", 120), ("Posto 2", 95), ("Posto 3", 143)]
maior_posto, maior = postos[0]
for posto, qtd in postos:
    if qtd > maior:
        maior_posto, maior = posto, qtd
print("Maior volume na semana:", maior_posto, "com", maior)''', pagina=True)
    n.secao("🚓 Administração e logística · Viaturas para revisão")
    n.code('''viaturas = [("VTR-01", 9800), ("VTR-02", 15200), ("VTR-03", 10050), ("VTR-12", 4300)]
limite_km = 10000 #@param {type:"slider", min:1000, max:20000, step:500}
for prefixo, km in viaturas:
    if km >= limite_km:
        print(prefixo, "-> agendar revisão (", km, "km )")''', pagina=True)
    n.secao("👥 Equipes e recursos · Horas extras da semana")
    n.code('''horas = [8, 10, 12, 8, 9]
jornada = 8
extras = 0
for h in horas:
    if h > jornada:
        extras = extras + (h - jornada)
print("Horas extras:", extras, "| média diária:", sum(horas) / len(horas))''', pagina=True)
    n.secao("📦 Bens apreendidos · Campos não preenchidos")
    n.code('''bens = [{"lacre": "LC-1001", "descricao": "aparelhos celulares", "setor": "Depósito 1"},
        {"lacre": "LC-1004", "descricao": "", "setor": "Depósito 1"},
        {"lacre": "", "descricao": "dispositivo de armazenamento", "setor": "Depósito 2"}]
for i in range(len(bens)):
    for campo, valor in bens[i].items():
        if valor == "":
            print("Registro", i + 1, "-> campo vazio:", campo)''', pagina=True)
    n.secao("📄 Mandados · Situação administrativa por unidade", "> Apenas o controle do expediente (recebido, cumprido, devolvido).")
    n.code('''mandados = [("DFLF", "cumprido"), ("DP Vale Seco", "recebido"), ("DFLF", "recebido"), ("DFLF", "cumprido")]
resumo = {}
for unidade, situacao in mandados:
    if unidade not in resumo:
        resumo[unidade] = {}
    resumo[unidade][situacao] = resumo[unidade].get(situacao, 0) + 1
print(resumo)''', pagina=True)
    n.construir("Atendimento ao cidadão: tempos de espera `[12, 25, 8, 30, 15]` minutos. Guarde em `resultado` a **média** com uma casa decimal.",
                'esperas = [12, 25, 8, 30, 15]\nresultado = None   # 🛠️ acumulador e len(), depois round(..., 1)\nprint(resultado)', "18.0", "Some e divida pela quantidade.")
    fim(n, "14 registros em 24 h; identificação formal confirmada (LAU-PAP-02)", "—", "LAU-CRIM-08 em andamento; requisição de exame de local",
        "cada área produz dados diferentes, mas os **padrões** são os mesmos: filtrar, contar, somar, comparar.")
    return n

# ======================================================================= 10
NOVIDADES = '''novos_documentos = ["Relatório", "Depoimento", "Ofício"]
novos_materiais = {"veiculos": 1, "dispositivos": 2}
novo_registro_temporal = ("16:45", "Ponto F")
novo_dispositivo = {"dispositivo": "CEL-004", "mensagens": 150, "imagens": 40, "videos": 5}
procedimento_atualizado = ("PROC-006", "Concluído")
pendencias_resolvidas = {"APF-0032/2026": 2}'''

DADOS_CASO = '''documentos = ["Depoimento", "Relatório", "Depoimento", "Laudo", "Relatório", "Depoimento", "Laudo"]
materiais = ["Aparelho celular", "Documento", "Fragmento de tecido", "Amostra biológica", "Impressão papilar", "Dispositivo de armazenamento"]
registros = [("08:00", "Ponto A"), ("09:30", "Ponto B"), ("11:20", "Ponto C"), ("14:10", "Ponto D")]
apreensoes = {"celulares": 8, "computadores": 2, "porcoes": 35, "documentos": 12, "dispositivos": 3}
flagrantes = [
    {"id": "APF-0031/2026", "documentos_recebidos": 8, "documentos_pendentes": 0},
    {"id": "APF-0032/2026", "documentos_recebidos": 6, "documentos_pendentes": 2},
    {"id": "APF-0033/2026", "documentos_recebidos": 7, "documentos_pendentes": 1},
]
dados_digitais = [
    {"dispositivo": "CEL-001", "mensagens": 320, "imagens": 85, "videos": 12},
    {"dispositivo": "CEL-002", "mensagens": 580, "imagens": 140, "videos": 28},
    {"dispositivo": "CEL-003", "mensagens": 210, "imagens": 65, "videos": 7},
]
procedimentos = [
    {"id": "PROC-001", "tipo": "Inquérito", "situacao": "Em andamento"},   # IP-0062/2026-DFLF
    {"id": "PROC-002", "tipo": "Flagrante", "situacao": "Formalizado"},    # APF-0031/2026
    {"id": "PROC-003", "tipo": "Flagrante", "situacao": "Formalizado"},    # APF-0032/2026
    {"id": "PROC-004", "tipo": "Flagrante", "situacao": "Formalizado"},    # APF-0033/2026
    {"id": "PROC-005", "tipo": "Relatório", "situacao": "Pendente"},
    {"id": "PROC-006", "tipo": "Exame", "situacao": "Pendente"},
]
laudos = [
    {"id": "LAU-CRIM-07/2026", "setor": "CRIM", "situacao": "concluído"},
    {"id": "LAU-CRIM-08/2026", "setor": "CRIM", "situacao": "em andamento"},
    {"id": "LAU-ML-03/2026",   "setor": "ML",   "situacao": "concluído"},
    {"id": "LAU-PAP-02/2026",  "setor": "PAP",  "situacao": "concluído"},
]'''

DESAFIOS = [
    ("Acrescente `novos_documentos` à lista `documentos`.", "Percorra `novos_documentos` com `for` e use `append`."),
    ("Some `novos_materiais` ao dicionário `apreensoes` (crie a chave se não existir).", "`apreensoes[k] = apreensoes.get(k, 0) + v` num `for k, v in ... .items()`."),
    ("Mostre o tipo de cada valor de `novo_dispositivo`.", "`for chave, valor in novo_dispositivo.items(): print(chave, type(valor))`."),
    ("Inclua `novo_registro_temporal` em `registros` e percorra numerando.", "Contador do capítulo 05."),
    ("Use `while` para conferir os flagrantes até achar o primeiro com pendência.", "`i = 0` e `while i < len(flagrantes) and flagrantes[i][\"documentos_pendentes\"] == 0: i += 1`."),
    ("Aplique `pendencias_resolvidas` (subtraia dos pendentes e some aos recebidos).", "Compare `flagrante[\"id\"]` com as chaves."),
    ("Liste os documentos de uma categoria escolhida.", "`for` + `if documento == categoria`."),
    ("Recalcule a contagem de documentos por categoria.", "Dicionário de contagem do capítulo 06."),
    ("Recalcule o total de unidades apreendidas.", "Acumulador sobre `apreensoes.values()`."),
    ("Inclua `novo_dispositivo` e recalcule os totais digitais.", "Três acumuladores do capítulo 07."),
    ("Liste os flagrantes que ainda têm pendências.", "`if flagrante[\"documentos_pendentes\"] > 0`."),
    ("Atualize o procedimento indicado e recalcule as situações.", "Procure o id com `for` e troque `situacao`."),
    ("Apresente indicadores: documentos, unidades, pendências, procedimentos pendentes.", "Use os resultados anteriores."),
    ("Produza um relatório textual com `print`.", "Uma linha por indicador, com rótulo."),
    ("Interprete: o que os números mostram e o que **não** mostram?", "Separe registros, pendências, hipóteses e lacunas."),
]

def c10():
    n = cap(10, """
    A autoridade policial reúne as equipes. Delegacia, Investigação, Inteligência, Operações, Polícia Técnico-Científica e Dados Digitais apresentam o que produziram desde o capítulo 01. É preciso **integrar**, gerar indicadores e um relatório de situação. Depois, novas informações chegam, e tudo precisa ser **atualizado**.
    """, "Como consolidar tudo em uma estrutura, calcular os indicadores a partir dos registros e atualizar quando a investigação avança?")
    n.secao("📂 Os registros do caso até aqui", "Os mesmos dados dos capítulos anteriores, reunidos (cada capítulo continua independente).")
    n.code(DADOS_CASO, pagina=True)
    n.secao("🧩 Atividade 1 · A gestão dos procedimentos")
    n.previsao("Quantos procedimentos estão **Formalizados**?", 'situacoes["Formalizado"]', "PROC-002, 003 e 004: os três flagrantes.")
    n.code('''situacoes = {}
for procedimento in procedimentos:
    situacao = procedimento["situacao"]
    if situacao in situacoes:
        situacoes[situacao] += 1
    else:
        situacoes[situacao] = 1
print(situacoes)
for procedimento in procedimentos:
    if procedimento["situacao"] == "Pendente":
        print("Pendente:", procedimento["id"], procedimento["tipo"])''', pagina=True)
    n.conferencia()
    n.secao("🧩 Atividade 2 · Integrar: dicionário aninhado", "Setor → (categoria → quantidade). Nenhum número é digitado à mão: **todos** são calculados dos registros.")
    n.visual('''ver_convergencia(["Delegacia", "Investigação", "Inteligência", "Operações", "Polícia técnico-científica", "Dados digitais"],
                 "Informações integradas", ["Processamento em Python", "Organização · Conferência · Contagem · Agrupamento", "Relatório", "Interpretação profissional"])''', "Fluxo de integração")
    n.code('''contagem = {}
for documento in documentos:
    contagem[documento] = contagem.get(documento, 0) + 1

total_unidades = 0
for quantidade in apreensoes.values():
    total_unidades += quantidade

total_mensagens, total_imagens, total_videos = 0, 0, 0
for d in dados_digitais:
    total_mensagens += d["mensagens"]
    total_imagens += d["imagens"]
    total_videos += d["videos"]

laudos_concluidos = 0
for l in laudos:
    if l["situacao"] == "concluído":
        laudos_concluidos += 1

resumo = {
    "delegacia": {"procedimentos": len(procedimentos), "flagrantes": len(flagrantes)},
    "investigacao": {"depoimentos": contagem["Depoimento"], "relatorios": contagem["Relatório"]},
    "inteligencia": {"registros_temporais": len(registros)},
    "operacoes": {"unidades_apreendidas": total_unidades},
    "policia_tecnico_cientifica": {"materiais_examinados": len(materiais), "laudos_concluidos": laudos_concluidos},
    "dados_digitais": {"mensagens": total_mensagens, "imagens": total_imagens, "videos": total_videos},
}
for setor, informacoes in resumo.items():
    print("SETOR:", setor)
    for categoria, quantidade in informacoes.items():
        print("  ", categoria, quantidade)''', pagina=True)
    n.visual('''for setor, info in resumo.items():
    ver_cartao(setor, info)''', "Cartões por setor")
    n.secao("🧩 Atividade 3 · Painel e relatório de situação")
    n.previsao("Qual é o percentual de laudos concluídos (sem %)?", "percentual_laudos", "3 de 4.")
    n.code('''percentual_laudos = round(laudos_concluidos / len(laudos) * 100, 1)
pendencias = 0
for f in flagrantes:
    pendencias += f["documentos_pendentes"]

print("RELATÓRIO DE SITUAÇÃO · IP-0062/2026-DFLF (fictício)")
print("-" * 52)
print("Documentos:", len(documentos), contagem)
print("Laudos concluídos:", laudos_concluidos, "de", len(laudos), f"({percentual_laudos} %)")
print("Unidades apreendidas (soma de categorias):", total_unidades)
print("Pendências documentais em flagrantes:", pendencias)
print("Procedimentos por situação:", situacoes)
print("-" * 52)
print("Situação: investigação em andamento. Conclusões cabem às autoridades competentes.")''', pagina=True)
    n.conferencia()
    n.visual('''ver_indicadores({"documentos": len(documentos), "laudos concluídos": f"{percentual_laudos} %", "unidades apreendidas": total_unidades, "pendências": pendencias}, "Painel do caso")
ver_barras(situacoes, "Procedimentos por situação", "procedimentos")''', "Painel")
    n.secao("🛠️ Desafio integrador", "A investigação continua. Chegaram novos documentos e materiais, um exame foi concluído, um novo registro temporal e outro relatório digital foram recebidos e pendências foram resolvidas.")
    n.code("#@title 📂 Novidades da investigação (dados fictícios) { display-mode: \"form\" }\n" + NOVIDADES + '\nprint("Novidades carregadas.")', form=True)
    tabela = "\n".join(f"| {k} | {d} | <details><summary>pista</summary>{p}</details> |" for k, (d, p) in enumerate(DESAFIOS, 1))
    n.md("### Os 15 desafios\n\n| # | Desafio | Pista gradual |\n|---|---|---|\n" + tabela +
         f"\n\n> O **gabarito comentado** está em um notebook separado: [gabarito_desafio_integrador.ipynb]({COLAB}colab/gabarito_desafio_integrador.ipynb). Tente antes de abrir.")
    n.code("# 🛠️ Desafios 1 a 6: atualizar os dados\n# escreva aqui\n")
    n.code("# 🛠️ Desafios 7 a 12: processar\n# escreva aqui\n")
    n.code("# 🛠️ Desafios 13 e 14: indicadores e relatório\n# escreva aqui\n")
    n.md("""**🗣️ Desafio 15 · Interpretação (dê dois cliques para escrever):**

- O que os números **mostram**:
- O que **não** mostram:
- Pendências e lacunas:
- Quem decide a partir daqui:""")
    n.code('''#@title ✅ Conferir a nova consolidação (depois dos desafios) { display-mode: "form" }
try:
    _ok = [
        ("documentos com 10 itens", len(documentos) == 10),
        ("apreensões com 'veiculos' = 1 e 'dispositivos' = 5", apreensoes.get("veiculos") == 1 and apreensoes.get("dispositivos") == 5),
        ("CEL-004 incluído em dados_digitais", any(d["dispositivo"] == "CEL-004" for d in dados_digitais)),
        ("APF-0032/2026 sem pendências", [f for f in flagrantes if f["id"] == "APF-0032/2026"][0]["documentos_pendentes"] == 0),
        ("PROC-006 concluído", [p for p in procedimentos if p["id"] == "PROC-006"][0]["situacao"] == "Concluído"),
    ]
    for _nome, _r in _ok:
        print("✅" if _r else "⬜", _nome)
except NameError:
    print("Execute as células anteriores (Ambiente de execução → Executar anteriores).")''', form=True)
    n.secao("🔗 Conexão com as próximas disciplinas do MBA", """
    | Fundamento praticado | Capítulo | Aplicação futura |
    |---|---|---|
    | Variáveis e tipos | 01 | representação e qualidade dos dados |
    | Condicionais | 02 | regras e filtros |
    | Repetição, contadores, acumuladores | 03 | processamento e indicadores |
    | Listas · tuplas | 04 · 05 | coleções e registros estruturados |
    | Dicionários, agrupamento, conferência | 06 | agregação, qualidade, *joins* |
    | Listas de dicionários | 07 | conjuntos de registros (JSON, tabelas) |
    | Leitura de erros | 08 | depuração e dados reais |
    | Integração e painel | 09 · 10 | Engenharia de Dados, Analytics e BI |
    | Funções e testes | 11 | reuso, bibliotecas de dados e qualidade |
    | Interpretação | todos | apoio à decisão (humana) |

    > Regras programadas (`if`, contagens) **não são inteligência artificial**. São a base sobre a qual dados confiáveis são construídos.
    """)
    n.visual('ver_fluxo(["Dados brutos", "Dados estruturados", "Processamento", "Informação", "Conhecimento", "Apoio à decisão"], "Do dado à decisão")', "Do dado à decisão")
    fim(n, "relatório de situação com indicadores calculados", "as linhas investigativas (fora do escopo do programa)", "LAU-CRIM-08; PROC-005 e PROC-006; pendências dos flagrantes",
        "integrar fontes e produzir indicadores é o trabalho da **Engenharia de Dados** e do **BI**; a decisão continua **humana**, com governança e responsabilidade.")
    return n

# ======================================================================= 11
def c11():
    n = cap(11, """
    Segunda-feira, 26/10/2026. Depois da reunião de integração, a gestão pede o **relatório de situação toda semana**, com os dados atualizados. Copiar e colar o código do capítulo 10 a cada semana é arriscado: basta mudar um trecho e esquecer outro. A equipe decide dar **um nome a cada passo** do algoritmo, escrever cada passo **uma única vez** e **testá-lo** com valores conhecidos antes de confiar no resultado.
    """, "Como escrever cada passo uma única vez, reaproveitá-lo e ter certeza de que ele calcula o que deveria?")
    n.secao("🧩 Atividade 1 · Criar e chamar: `def` e `return`", """
    | Termo | No exemplo |
    |---|---|
    | **definição** | `def percentual(parte, total):` e o corpo recuado |
    | **parâmetros** | `parte`, `total` (nomes que recebem os valores) |
    | **chamada** e **argumentos** | `percentual(3, 4)`: `3` e `4` |
    | **valor de retorno** | o que o `return` devolve |

    O `def` sozinho **não executa nada**: só ensina o Python a fazer. A função trabalha quando é **chamada**.
    """)
    n.previsao("O que `percentual(3, 4)` devolve?", "percentual(3, 4)", "3 de 4 laudos: 3 / 4 * 100 = 75,0.")
    n.code('''def percentual(parte, total):
    if total == 0:
        return 0.0
    return round(parte / total * 100, 1)

def em_minutos(horas, minutos):
    return horas * 60 + minutos

print(percentual(3, 4))
print(percentual(9, 12))
intervalo = em_minutos(7, 40) - em_minutos(6, 10)
print("Comunicação → perícia:", intervalo, "minutos")''', pagina=True)
    n.conferencia()
    n.code('''#@title 🧪 Experimentar: a ordem dos argumentos importa
parte = 3 #@param {type:"slider", min:0, max:4}
total = 4 #@param {type:"slider", min:1, max:4}
print("percentual(parte, total) =", percentual(parte, total))
print("percentual(total, parte) =", percentual(total, parte), " ← ordem trocada: não dá erro, dá resultado sem sentido")''', form=True)
    n.secao("🧩 Atividade 2 · Funções com repetição e decisão, e uma que chama outra", """
    Os mesmos padrões do capítulo 10 (contar, somar), agora com **nome**. `contar_por` serve para **qualquer** lista de dicionários e **qualquer** campo: é escrita uma vez e usada várias.
    """)
    n.previsao('Quantos laudos estão `"concluído"` segundo `contar_por(laudos, "situacao")`?', 'contar_por(laudos, "situacao")["concluído"]', "LAU-CRIM-07, LAU-ML-03 e LAU-PAP-02.")
    n.code('''laudos = [
    {"id": "LAU-CRIM-07/2026", "setor": "CRIM", "situacao": "concluído"},
    {"id": "LAU-CRIM-08/2026", "setor": "CRIM", "situacao": "em andamento"},
    {"id": "LAU-ML-03/2026", "setor": "ML", "situacao": "concluído"},
    {"id": "LAU-PAP-02/2026", "setor": "PAP", "situacao": "concluído"},
]
flagrantes = [
    {"id": "APF-0031/2026", "documentos_pendentes": 0},
    {"id": "APF-0032/2026", "documentos_pendentes": 2},
    {"id": "APF-0033/2026", "documentos_pendentes": 1},
]

def contar_por(lista, campo):
    contagem = {}
    for registro in lista:
        valor = registro[campo]
        contagem[valor] = contagem.get(valor, 0) + 1
    return contagem

def total_pendencias(lista):
    total = 0
    for registro in lista:
        total = total + registro["documentos_pendentes"]
    return total

def situacao_documental(flagrante):
    if flagrante["documentos_pendentes"] == 0:
        return "completo"
    else:
        return "com pendências"

print(contar_por(laudos, "situacao"))
print(contar_por(laudos, "setor"))
print("Pendências:", total_pendencias(flagrantes))
for flagrante in flagrantes:
    print(flagrante["id"], "→", situacao_documental(flagrante))''', pagina=True)
    n.conferencia()
    n.md("> 💡 O `return total` fica **alinhado com o `for`**: só depois de percorrer a lista toda. Recuado para dentro do `for`, a função terminaria na **primeira volta**.")
    n.visual('ver_fluxo(["chamada: contar_por(laudos, \\"situacao\\")", "parâmetros: lista = laudos · campo = \\"situacao\\"", "corpo: percorre e conta", "return contagem", "o valor volta para quem chamou"], "O caminho de uma chamada")', "O caminho de uma chamada")
    n.secao("🧩 Atividade 3 · `print` não é `return`", "`print` **mostra** na tela; `return` **devolve** o valor para o programa continuar. Uma função sem `return` devolve `None` (\u201cnada\u201d).")
    n.code('''def mostrar_pendencias(lista):
    total = 0
    for registro in lista:
        total = total + registro["documentos_pendentes"]
    print(total)               # mostra, mas não devolve

resultado = mostrar_pendencias(flagrantes)
print("guardado:", resultado)
print(resultado + 1)           # TypeError: None não soma''', erro=True)
    n.md("Leia a **última linha**: `TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'`. O `3` apareceu na tela, mas **não voltou** para o programa. A correção é trocar `print(total)` por `return total`.")
    n.code('''#@title 🎯 Quiz: print ou return? { display-mode: "form" }
pergunta_1 = "escolha" #@param ["escolha", "print", "return"]
pergunta_2 = "escolha" #@param ["escolha", "print", "return"]
pergunta_3 = "escolha" #@param ["escolha", "o total", "None"]
_q = [("1. Para guardar o resultado numa variável e continuar calculando, use", pergunta_1, "return"),
      ("2. Para apenas mostrar uma mensagem a quem lê, use", pergunta_2, "print"),
      ("3. Uma função sem return devolve", pergunta_3, "None")]
for _t, _r, _c in _q:
    if _r == "escolha":
        print(_t, "→ escolha uma opção")
    else:
        conferir(_r, _c, _t + " " + _c + ".")''', form=True)
    n.secao("🧩 Atividade 4 · Testar antes de confiar: `assert`", """
    Cada função é conferida com valores **conhecidos**, como no teste de mesa: o caso comum, o caso **vazio** e o caso **no limite**. `assert condição` segue em silêncio se a condição for verdadeira e **para** com `AssertionError` se for falsa.
    """)
    n.code('''assert percentual(3, 4) == 75.0
assert percentual(0, 4) == 0.0
assert percentual(1, 0) == 0.0
assert em_minutos(6, 10) == 370
assert contar_por([], "situacao") == {}
assert contar_por(laudos, "setor") == {"CRIM": 2, "ML": 1, "PAP": 1}
assert total_pendencias([]) == 0
assert total_pendencias(flagrantes) == 3
assert situacao_documental({"id": "X", "documentos_pendentes": 0}) == "completo"
print("Todos os testes passaram.")''', pagina=True)
    n.md("> ✏️ **Mudança ao vivo:** na Atividade 2, recue `return total` para dentro do `for` em `total_pendencias`, execute a célula e depois os testes. Qual `assert` falha primeiro? (Resposta: `total_pendencias([]) == 0`. Com a lista vazia o `for` não dá nenhuma volta, nenhum `return` é alcançado e a função devolve `None`. Com a lista do caso, devolveria só o primeiro valor, `0`, em vez de `3`.)")
    n.secao("🧩 Atividade 5 · Cada passo, uma função: o relatório semanal", """
    O algoritmo do relatório, em português: **(1)** contar os laudos por situação; **(2)** calcular o percentual concluído; **(3)** somar as pendências; **(4)** escrever o relatório. Cada passo já existe como função; falta a função que **chama as outras**.
    """)
    n.code('''def relatorio_semanal(semana, laudos, flagrantes):
    situacoes = contar_por(laudos, "situacao")
    concluidos = situacoes.get("concluído", 0)
    print("RELATÓRIO SEMANAL ·", semana, "· IP-0062/2026-DFLF (fictício)")
    print("Laudos concluídos:", concluidos, "de", len(laudos), f"({percentual(concluidos, len(laudos))} %)")
    print("Pendências documentais em flagrantes:", total_pendencias(flagrantes))
    for flagrante in flagrantes:
        if situacao_documental(flagrante) != "completo":
            print("  conferir:", flagrante["id"])
    print("Situação: investigação em andamento. Conclusões cabem às autoridades competentes.")

relatorio_semanal("26/10/2026", laudos, flagrantes)''', pagina=True)
    n.md("Na semana seguinte, chegam atualizações: o **LAU-CRIM-08** é concluído e o **APF-0032/2026** recebe os documentos pendentes. Nenhuma linha das funções muda: só os **dados**.")
    n.code('''laudos[1]["situacao"] = "concluído"
flagrantes[1]["documentos_pendentes"] = 0
relatorio_semanal("02/11/2026", laudos, flagrantes)''', pagina=True)
    n.visual('''ver_indicadores({"laudos concluídos": f"{percentual(contar_por(laudos, 'situacao').get('concluído', 0), len(laudos))} %", "pendências": total_pendencias(flagrantes)}, "Painel da semana (calculado pelas funções)")''', "Painel")
    n.md("> ⚖️ O relatório **organiza e resume** registros; não avalia provas, não indica autoria e não conclui nada sobre a investigação. Quem interpreta são as equipes e as autoridades competentes.")
    n.construir("""
    Crie a função `percentual_concluido(lista)` que **devolve** o percentual de laudos com situação `"concluído"` (use `contar_por` e `percentual`). Guarde em `resultado` o valor para esta lista de teste:
    ```python
    teste = [{"situacao": "concluído"}, {"situacao": "em andamento"}, {"situacao": "concluído"}, {"situacao": "concluído"}]
    ```
    """, '''teste = [{"situacao": "concluído"}, {"situacao": "em andamento"}, {"situacao": "concluído"}, {"situacao": "concluído"}]

# 🛠️ def percentual_concluido(lista):
#        ...
#        return ...

resultado = None   # 🛠️ percentual_concluido(teste)
print(resultado)''', "75.0", "contar_por(lista, 'situacao').get('concluído', 0) dá a parte; len(lista) dá o total.")
    fim(n, "relatório semanal gerado por funções testadas; em 02/11, 4 de 4 laudos concluídos e 1 pendência documental", "—", "PROC-005 e PROC-006 seguem pendentes",
        "funções são a unidade de **reuso** e de **teste**: bibliotecas de dados são coleções de funções, e testar com valores conhecidos é parte da **qualidade de dados**.")
    return n

# ======================================================================= gabarito do desafio
def gabarito():
    n = NB("🔑 Gabarito comentado · Desafio integrador", "Caso Lago Feio · capítulo 10", selo="🔑 Gabarito")
    n.md(AVISO + "\n\n> Notebook **autocontido**: começa com os registros do caso e as novidades do desafio.")
    n.code(DADOS_CASO + "\n\n# Novidades do desafio\n" + NOVIDADES)
    n.md("### Desafios 1 a 6 · atualizar\n\nAtualizar é **acrescentar** (`append`), **somar numa chave** (`get(k, 0) + v`) ou **trocar um valor** achado com `for` + `if`.")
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
    print("5) sem pendência:", flagrantes[i]["id"])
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
    n.md("### Desafios 7 a 12 · processar\n\nOs mesmos padrões dos capítulos, sobre dados atualizados: o resultado muda porque os **registros** mudaram.")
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

# 9) total de unidades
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

print("=" * 52)
print("RELATÓRIO CONSOLIDADO · IP-0062/2026-DFLF (fictício)")
print("=" * 52)
print("Documentos:", len(documentos), contagem)
print("Unidades apreendidas (soma de categorias):", total)
print("Registros temporais documentados:", len(registros))
print("Dados digitais:", total_mensagens, "mensagens,", total_imagens, "imagens,", total_videos, "vídeos")
print("Pendências documentais em flagrantes:", pendencias)
print("Procedimentos por situação:", situacoes)
print("Situação geral: investigação em andamento.")''')
    n.visual('ver_indicadores({"documentos": len(documentos), "unidades": total, "pendências": pendencias, "procedimentos pendentes": situacoes.get("Pendente", 0)}, "Nova consolidação")', "Indicadores")
    n.md("""### Desafio 15 · interpretação comentada

- **Mostram:** volume e andamento dos registros: 10 documentos, 63 unidades apreendidas, 1 pendência documental (APF-0033/2026), 1 procedimento pendente (PROC-005).
- **Não mostram:** autoria, culpabilidade, relação entre as apreensões e a morte, relevância de mensagens ou de registros temporais.
- **Lacunas:** conteúdo dos documentos e laudos; significado dos dados digitais; LAU-CRIM-08 em andamento.
- **Quem decide:** autoridade policial, perícia, Ministério Público e Judiciário, cada um na sua competência. O programa organizou os dados para essa análise.""")
    return n

NOTEBOOKS = {c[0]: f for c, f in zip(CAPS, [c00, c01, c02, c03, c04, c05, c06, c07, c08, c09, c10, c11])}
NOTEBOOKS["gabarito_desafio_integrador"] = gabarito
