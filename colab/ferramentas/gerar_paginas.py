# Gera a página do GitHub da prática integrada com as saídas REAIS de cada trecho de código.
#   python3 colab/ferramentas/gerar_paginas.py   (a partir da raiz)
import io, os, sys, contextlib, textwrap
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pratica import DADOS, _q
from nb import COLAB

NB_URL = COLAB + "colab/pratica-integrada/pratica_integrada.ipynb"
GAB_URL = COLAB + "colab/pratica-integrada/gabarito_pratica_integrada.ipynb"
BADGE = "https://colab.research.google.com/assets/colab-badge.svg"
ns = {}

def rodar(codigo):
    codigo = textwrap.dedent(codigo).strip()
    for nome in DADOS:
        codigo = codigo.replace(f"@@{nome}@@", _q(nome))
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(codigo, ns)
    return f"```python\n{codigo}\n```\n\n**Resultado:**\n\n```text\n{buf.getvalue().rstrip()}\n```\n"

def etapa(num, titulo, grupo, contexto, problema, estrutura, algoritmo, codigos, interpretacao):
    s = f"\n---\n\n## Etapa {num:02d} · {titulo}\n\n`👥 {grupo}` · [▶️ abrir no Colab]({NB_URL})\n\n"
    s += f"**🎬 Contexto.** {contexto}\n\n**❓ Problema.** {problema}\n\n**🧱 Por que esta estrutura?** {estrutura}\n\n"
    s += f"<details><summary><b>📝 Algoritmo em português estruturado</b></summary>\n\n```text\n{textwrap.dedent(algoritmo).strip()}\n```\n\n</details>\n\n"
    s += "> 🔮 **Antes de ler o resultado, preveja.**\n\n"
    for c in codigos:
        s += rodar(c) + "\n"
    s += f"**💬 Interpretação.**\n\n{interpretacao}\n"
    return s

p = []
p.append(f"""<div align="center">

# Python: Do Raciocínio à Execução

### 🧩 Atividade prática integrada ao contexto policial

[🏠 Início](../../README.md) · [🧪 Laboratório virtual](../README.md) · [🟦 Parte 1](../../PARTE_1.md) · [🟩 Parte 2](../../PARTE_2.md) · [🕵️ Caso Rio Morto](../caso-rio-morto/README.md)

[![Abrir no Colab]({BADGE})]({NB_URL})

</div>

> ⚖️ **Material complementar, independente e não oficial.** História **inteiramente fictícia**: Rio Morto, o Vereador X, as unidades, os identificadores e todos os dados foram inventados. Resultados de exames digitais e de inteligência são **conjuntos sintéticos**. Os programas organizam, conferem, contam, somam e agrupam; **não** indicam autoria, suspeição ou culpabilidade, **não** avaliam a validade jurídica de prisões e **não** substituem análise pericial, investigativa ou jurídica. Veja o [aviso de independência](../../DISCLAIMER.md).

## 🎯 Objetivo

Usar **uma história contínua** para praticar os fundamentos já estudados (variáveis, tipos, condicionais, repetição, listas, tuplas e dicionários) em problemas parecidos com os do dia a dia das diferentes carreiras da Polícia Civil: delegados, agentes, peritos criminais, médicos-legistas, papiloscopistas, inteligência e gestão.

A história é o **contexto**. O pensamento computacional é o **objeto**. Python é o **instrumento**.

## 🎬 A história

Numa segunda-feira de manhã, a **Delegacia Fictícia de Rio Morto (DFRM)** recebe a comunicação de que o **Vereador X**, do município fictício de **Rio Morto**, foi encontrado sem vida em uma área rural, com indícios de morte violenta. A autoridade policial de plantão determina as providências iniciais; agentes organizam as informações preliminares; Criminalística, Papiloscopia e Medicina Legal são acionadas.

Com o passar dos dias chegam documentos, depoimentos, registros, vestígios, informações digitais e relatórios de inteligência. Novas diligências levam a apreensões e a autos de prisão em flagrante, cuja eventual relação com a morte **permanece objeto de investigação**. O volume cresce, e todas as equipes passam a ter a mesma necessidade: **organizar, conferir, processar e interpretar dados**.

> A história **não** termina com a solução do caso. Termina com você sabendo organizar, processar, relacionar e interpretar informações com Python.

![Percurso da atividade: dez etapas, cada uma ligada a um fundamento de Python](assets/diagramas/percurso.svg)

```mermaid
flowchart LR
    A[Acontecimento policial] --> B[Produção de dados] --> C[Problema] --> D[Estrutura]
    D --> E[Raciocínio lógico] --> F[Python] --> G[Execução] --> H[Interpretação]
```

## 🧭 Como usar

| Onde | O quê |
|---|---|
| **Esta página (GitHub)** | ler a história, o raciocínio, o código e o resultado de cada etapa |
| [**Notebook no Colab**]({NB_URL}) | executar, mudar valores nos formulários, acompanhar cada volta do `for`, resolver os desafios com verificação automática |
| **Seu Ubuntu** | copiar qualquer trecho para um arquivo `.py` e executar com `python3` |

1. Clique no botão **Abrir no Colab** e entre com uma conta Google.
2. Faça **Arquivo → Salvar uma cópia no Drive**: suas alterações ficam na sua cópia, e o original não muda.
3. Execute primeiro a célula **🔧 Infraestrutura didática** (ela só desenha cartões, tabelas e gráficos) e depois as etapas **em ordem**.
4. Em cada etapa: **Prever → Executar → Observar → Explicar → Modificar**.

| Nível | O que você faz |
|---|---|
| 👀 **Acompanhar** | lê a história, prevê o resultado e executa o código pronto |
| 🧪 **Experimentar** | muda valores nos formulários (campos, listas, controles deslizantes, caixas de seleção) e compara |
| 🛠️ **Construir** | resolve a construção de cada etapa e os 15 desafios da etapa 10, com pistas graduais |

## 👥 Trabalho em grupo (opcional)

Todos trabalham sobre **a mesma** história; cada grupo contribui com uma parte e, na etapa 09, os resultados são consolidados. Vale assumir uma perspectiva diferente da sua carreira.

| Grupo | Etapas principais |
|---|---|
| Delegacia e plantão | 01 · 06 |
| Investigação | 03 · 08 |
| Inteligência | 04 |
| Operações | 05 |
| Criminalística · Medicina Legal · Papiloscopia | 02 |
| Dados digitais | 07 |
| Análise de dados e gestão | 09 · 10 |

## 🗺️ Sumário

| Etapa | Acontecimento | Fundamento | Módulo |
|---|---|---|---|
| [01](#etapa-01--uma-ocorrência-no-início-do-plantão) | Uma ocorrência no início do plantão | variáveis e tipos | [03](../../03-variaveis-e-tipos/README.md) |
| [02](#etapa-02--o-atendimento-ao-local-e-os-primeiros-registros) | O atendimento ao local | listas | [10](../../10-listas/README.md) |
| [03](#etapa-03--a-investigação-começa-a-ganhar-volume) | A investigação ganha volume | contador, dicionário de contagem | [09](../../09-repeticao/README.md) · [12](../../12-dicionarios/README.md) |
| [04](#etapa-04--a-participação-da-inteligência-policial) | A inteligência policial | tuplas e cronologia | [11](../../11-tuplas/README.md) |
| [05](#etapa-05--os-desdobramentos-da-investigação) | Os desdobramentos | dicionários e acumulador | [12](../../12-dicionarios/README.md) |
| [06](#etapa-06--os-registros-de-prisão-em-flagrante) | Os flagrantes | lista de dicionários e filtros | [12](../../12-dicionarios/README.md) |
| [07](#etapa-07--os-dispositivos-móveis-e-os-dados-digitais) | Os dados digitais | consolidação e booleanos | [05](../../05-logica-e-condicionais/README.md) · [12](../../12-dicionarios/README.md) |
| [08](#etapa-08--a-gestão-dos-procedimentos-policiais) | A gestão dos procedimentos | agrupamento por situação | [12](../../12-dicionarios/README.md) |
| [09](#etapa-09--integrando-as-informações) | Integrando as informações | dicionários aninhados | [12](../../12-dicionarios/README.md) |
| [10](#etapa-10--desafio-integrador) | Desafio integrador | todos | [13](../../13-do-portugues-ao-python/README.md) |
""")

p.append(etapa(1, "Uma ocorrência no início do plantão", "Delegacia e plantão",
    "A delegacia registra a comunicação inicial. Há poucos dados, e a identificação formal ainda depende da Papiloscopia.",
    "Como representar essas informações em um programa?",
    "Cada informação é uma **variável**: um nome ligado a um valor. O tipo acompanha o valor: texto (`str`), número inteiro (`int`), verdadeiro ou falso (`bool`).",
    """
    registro = "RO-0147/2026-DFRM"
    vitimas = 1
    identificacao_confirmada = Falso
    escreva(registro, vitimas, identificacao_confirmada)
    escreva(tipo(vitimas))
    """,
    ['''
    registro = "RO-0147/2026-DFRM"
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
    ''', '''
    print(type(registro))
    print(type(vitimas))
    print(type(identificacao_confirmada))
    '''],
    "Quantidade de pessoas é contagem (`int`); situações sim/não são `bool`; identificadores são texto. No Colab, cartões mostram **nome → valor → tipo** e um formulário permite mudar os valores."))

p.append(etapa(2, "O atendimento ao local e os primeiros registros", "Criminalística · Papiloscopia · Medicina Legal",
    "Criminalística, Papiloscopia e Medicina Legal atuam em suas competências. Materiais são registrados e encaminhados para exames.",
    "Como guardar vários elementos relacionados em **uma única** variável?",
    "A **lista** mantém a ordem de registro, cresce com `append` e é consultada por **índice** (começa em 0).",
    """
    materiais = ["Aparelho celular", "Documento", ...]
    escreva(tamanho(materiais))
    escreva(materiais[0])
    materiais.adicionar("Dispositivo de armazenamento")
    para material em materiais:
        escreva(material)
    """,
    ['''
    materiais = @@materiais_local@@

    print(len(materiais))
    print(materiais[0])
    print(materiais[2])
    ''', '''
    materiais.append("Dispositivo de armazenamento")
    for material in materiais:
        print("-", material)
    print(len(materiais), "materiais")
    '''],
    "| Índice 0 | Índice 1 | Índice 2 | Índice 3 | Índice 4 | Índice 5 |\n|---|---|---|---|---|---|\n| Celular | Documento | Tecido | Amostra | Impressão | Dispositivo |\n\nO nome do material é só um rótulo: o que ele significa cabe ao laudo."))

p.append(etapa(3, "A investigação começa a ganhar volume", "Investigação",
    "Depoimentos, relatórios e laudos passam a integrar o inquérito IP-0062/2026-DFRM. A autoridade policial pede uma consolidação quantitativa.",
    "Quantos documentos foram recebidos? Quantos de cada categoria?",
    "Um **contador** responde \"quantos de um tipo\"; um **dicionário de contagem** (categoria → quantidade) responde \"quantos de cada tipo\" de uma vez.",
    """
    contagem = {}
    para documento em documentos:
        se documento em contagem:
            contagem[documento] = contagem[documento] + 1
        senão:
            contagem[documento] = 1
    """,
    ['''
    documentos = @@documentos@@

    total_depoimentos = 0
    for documento in documentos:
        if documento == "Depoimento":
            total_depoimentos += 1
    print(len(documentos), "documentos;", total_depoimentos, "depoimentos")
    ''', '''
    contagem = {}
    for documento in documentos:
        if documento in contagem:
            contagem[documento] += 1
        else:
            contagem[documento] = 1
        print("leu", documento, "->", contagem)
    '''],
    "Cada volta lê um documento e atualiza **uma** chave. No Colab, uma tabela mostra o dicionário volta a volta e um gráfico de barras mostra o resultado."))

p.append(etapa(4, "A participação da inteligência policial", "Inteligência",
    "A inteligência disponibiliza **registros temporais previamente documentados**, ligados a pontos **simbólicos** (A, B, C, D), sem correspondência com locais ou pessoas reais.",
    "Como organizar os registros em ordem cronológica sem desfazer cada par horário–local?",
    "Cada registro é **fixo** (horário e local andam juntos): **tupla**. O conjunto pode crescer: **lista** de tuplas. O `for` **desempacota** cada tupla em duas variáveis.",
    """
    contador = 0
    para horario, local em registros:
        contador = contador + 1
        escreva(contador, horario, local)
    """,
    ['''
    registros = [
        ("08:00", "Ponto A"),
        ("09:30", "Ponto B"),
        ("11:20", "Ponto C"),
        ("14:10", "Ponto D")
    ]

    contador = 0
    for horario, local in registros:
        contador += 1
        print(contador, horario, local)
    '''],
    "| Volta | Tupla processada | `contador` |\n|---|---|---|\n| 1 | `(\"08:00\", \"Ponto A\")` | 1 |\n| 2 | `(\"09:30\", \"Ponto B\")` | 2 |\n| 3 | `(\"11:20\", \"Ponto C\")` | 3 |\n| 4 | `(\"14:10\", \"Ponto D\")` | 4 |\n\nNo Colab, um controle deslizante escolhe a volta e destaca a tupla processada. Tentar alterar uma tupla gera `TypeError`. ⚠️ Registros temporais mostram **o que foi documentado**: não comprovam presença nem autoria."))

p.append(etapa(5, "Os desdobramentos da investigação", "Operações",
    "Novas diligências, com mandados expedidos pela Justiça, resultam em apreensões. A delegacia consolida os quantitativos registrados pelas equipes.",
    "Como guardar quantidades **com o nome** de cada categoria e somá-las?",
    "O **dicionário** liga **chave → valor**: buscamos pela categoria, não pela posição. `values()` entrega só as quantidades para o **acumulador**.",
    """
    total = 0
    para quantidade em apreensoes.valores():
        total = total + quantidade
    escreva(total)
    """,
    ['''
    apreensoes = @@apreensoes@@

    print(apreensoes["celulares"])
    for material, quantidade in apreensoes.items():
        print(material, quantidade, type(quantidade).__name__)
    ''', '''
    total = 0
    for quantidade in apreensoes.values():
        total += quantidade
    print(total)
    '''],
    "| Chave | Valor | Tipo |\n|---|---:|---|\n| celulares | 8 | int |\n| computadores | 2 | int |\n| porcoes | 35 | int |\n| documentos | 12 | int |\n| dispositivos | 3 | int |\n\n📏 O total é apenas a **soma de unidades** de categorias diferentes: não representa massa de substâncias, valor econômico nem gravidade criminal."))

p.append(etapa(6, "Os registros de prisão em flagrante", "Delegacia e plantão",
    "São formalizados autos de prisão em flagrante. O plantão acompanha a **organização administrativa**: alguns documentos chegaram, outros aguardam complementação.",
    "Quais registros têm pendências documentais cadastradas?",
    "Cada auto é um **dicionário** (campos com nome); o conjunto é uma **lista de dicionários**. Filtrar = `for` + `if`.",
    """
    para flagrante em flagrantes:
        se flagrante["documentos_pendentes"] > 0:
            escreva(flagrante["id"], flagrante["documentos_pendentes"])
    """,
    ['''
    flagrantes = @@flagrantes@@

    total_pendencias = 0
    for flagrante in flagrantes:
        if flagrante["documentos_pendentes"] > 0:
            print(flagrante["id"], flagrante["documentos_pendentes"])
        total_pendencias += flagrante["documentos_pendentes"]
    print("Total de pendências:", total_pendencias)
    '''],
    "No Colab, uma lista de seleção filtra **todos**, **sem** ou **com** pendências cadastradas. ⚖️ Ausência de pendência administrativa **não** diz nada sobre a validade jurídica da prisão."))

p.append(etapa(7, "Os dispositivos móveis e os dados digitais", "Dados digitais · Criminalística",
    "Dispositivos apreendidos passam por **exames autorizados judicialmente**; relatórios técnicos chegam com quantitativos, e informações de redes sociais **já documentadas** são incorporadas. Aqui tudo é **sintético**: não há extração, consulta a perfis ou acesso a aparelhos.",
    "Como consolidar os quantitativos dos relatórios?",
    "Três **acumuladores** no mesmo `for` sobre a lista de dicionários; um campo `bool` (`documentado`) serve de filtro direto no `if`.",
    """
    para dispositivo em dados_digitais:
        total_mensagens = total_mensagens + dispositivo["mensagens"]
        ...
    """,
    ['''
    dados_digitais = @@dados_digitais@@

    total_mensagens = 0
    total_imagens = 0
    total_videos = 0
    for dispositivo in dados_digitais:
        total_mensagens += dispositivo["mensagens"]
        total_imagens += dispositivo["imagens"]
        total_videos += dispositivo["videos"]

    print("Mensagens:", total_mensagens)
    print("Imagens:", total_imagens)
    print("Vídeos:", total_videos)
    ''', '''
    redes_sociais = @@redes_sociais@@

    for registro in redes_sociais:
        if registro["documentado"]:
            print(registro["id"], registro["categoria"])
    '''],
    "🧠 Mais de mil mensagens **não** significam mais informação relevante. Quantidade é volume; relevância depende de **análise profissional e de contexto**."))

p.append(etapa(8, "A gestão dos procedimentos policiais", "Investigação · Gestão",
    "Inquérito, flagrantes, relatórios e exames passam a ser acompanhados pela delegacia: alguns concluídos, outros em andamento ou pendentes.",
    "Como acompanhar o andamento administrativo por situação?",
    "Filtrar pela chave `situacao` e **agrupar** com um dicionário de contagem.",
    """
    situacoes = {}
    para procedimento em procedimentos:
        situacao = procedimento["situacao"]
        se situacao em situacoes: situacoes[situacao] = situacoes[situacao] + 1
        senão: situacoes[situacao] = 1
    """,
    ['''
    procedimentos = @@procedimentos@@

    for procedimento in procedimentos:
        if procedimento["situacao"] == "Pendente":
            print(procedimento["id"], procedimento["tipo"])

    situacoes = {}
    for procedimento in procedimentos:
        situacao = procedimento["situacao"]
        if situacao in situacoes:
            situacoes[situacao] += 1
        else:
            situacoes[situacao] = 1
    print(situacoes)
    '''],
    "No Colab, uma lista de seleção filtra por situação e mostra quantos registros atendem ao filtro, com tabela e gráfico."))

p.append(etapa(9, "Integrando as informações", "Todos os grupos",
    "A autoridade policial reúne as equipes. Cada setor apresenta o que produziu.",
    "Como consolidar tudo em uma estrutura, **calculando** os números a partir das etapas anteriores?",
    "Um **dicionário aninhado**: setor → (categoria → quantidade). É chave → valor, um nível acima. Nada é digitado à mão: cada número vem dos registros.",
    """
    para setor, informacoes em resumo.itens():
        escreva("SETOR:", setor)
        para categoria, quantidade em informacoes.itens():
            escreva(categoria, quantidade)
    """,
    ['''
    resumo = {
        "delegacia": {"procedimentos": len(procedimentos), "flagrantes": len(flagrantes)},
        "investigacao": {"depoimentos": contagem["Depoimento"], "relatorios": contagem["Relatório"]},
        "inteligencia": {"registros_temporais": len(registros)},
        "operacoes": {"unidades_apreendidas": total},
        "policia_tecnico_cientifica": {"laudos_recebidos": contagem["Laudo"], "materiais_do_local": len(materiais)},
        "dados_digitais": {"mensagens": total_mensagens, "imagens": total_imagens, "videos": total_videos},
    }

    for setor, informacoes in resumo.items():
        print("SETOR:", setor)
        for categoria, quantidade in informacoes.items():
            print("  ", categoria, quantidade)
    '''],
    """```mermaid
flowchart TD
    A[Delegacia] --> G[Informações integradas]
    B[Investigação] --> G
    C[Inteligência] --> G
    D[Operações policiais] --> G
    E[Polícia técnico-científica] --> G
    F[Dados digitais] --> G
    G --> H[Processamento em Python]
    H --> I[Organização] & J[Conferência] & K[Contagem] & L[Agrupamento]
    I & J & K & L --> M[Relatório consolidado]
    M --> N[Interpretação profissional]
```

No Colab, o mesmo fluxo é desenhado pela célula de infraestrutura (sem depender de Mermaid)."""))

p.append(f"""
---

## Etapa 10 · Desafio integrador

`👥 Análise de dados e gestão (com todos)` · [▶️ abrir no Colab]({NB_URL})

**🎬 Contexto.** A investigação continua: chegaram novos documentos e materiais, um procedimento mudou de situação, um novo registro temporal foi recebido, outros dados digitais foram disponibilizados e pendências foram resolvidas.

**❓ Problema.** Atualizar os conjuntos de dados e produzir uma nova consolidação.

| # | Desafio | # | Desafio |
|---|---|---|---|
| 1 | acrescentar elementos às listas | 9 | somar quantitativos de materiais |
| 2 | atualizar valores nos dicionários | 10 | consolidar os registros digitais |
| 3 | identificar os tipos de dados | 11 | identificar pendências cadastradas |
| 4 | percorrer registros com `for` | 12 | agrupar procedimentos por situação |
| 5 | usar `while` em uma conferência | 13 | apresentar indicadores |
| 6 | aplicar condicionais | 14 | produzir um relatório textual |
| 7 | filtrar por categoria | 15 | interpretar os resultados |
| 8 | contabilizar documentos | | |

No notebook, cada desafio tem uma **pista gradual** (que só aparece quando você clica) e uma célula ✅ confere a nova consolidação. O **gabarito comentado** fica em um notebook separado: [![Abrir no Colab]({BADGE})]({GAB_URL}) — tente antes de abrir.

## 🔗 Conexão com as próximas disciplinas do MBA

| Fundamento praticado | Aplicação futura |
|---|---|
| Variáveis e tipos | representação, modelagem e qualidade dos dados |
| Listas · tuplas · dicionários | coleções, registros estruturados, dados por campos |
| Listas de dicionários | conjuntos de registros (como JSON e tabelas) |
| Condicionais e filtragem | regras e consultas |
| Repetição | processamento de dados |
| Contadores · acumuladores · agrupamento | indicadores, agregação, análise descritiva |
| Conferência | qualidade de dados |
| Integração | Engenharia de Dados |
| Gráficos e painéis | Analytics e Business Intelligence |
| Interpretação | apoio à tomada de decisão (humana) |

```mermaid
flowchart LR
    A[Dados brutos] --> B[Dados estruturados] --> C[Processamento] --> D[Informação] --> E[Conhecimento] --> F[Apoio à decisão]
```

> Regras programadas (`if`, contagens) **não são inteligência artificial**. São a base sobre a qual dados confiáveis são construídos.

## 📂 Arquivos desta atividade

| Arquivo | Conteúdo |
|---|---|
| [`pratica_integrada.ipynb`](pratica_integrada.ipynb) | notebook principal (autocontido: os dados estão nas células) |
| [`gabarito_pratica_integrada.ipynb`](gabarito_pratica_integrada.ipynb) | gabarito comentado, também autocontido |
| [`dados/dados_ficticios.json`](dados/dados_ficticios.json) | os mesmos dados sintéticos em JSON, para consulta |
| [`VALIDACAO.md`](VALIDACAO.md) | o que foi e o que não foi testado |

---

<div align="center">

[🏠 Início](../../README.md) · [🧪 Laboratório virtual](../README.md) · [🕵️ Caso Rio Morto](../caso-rio-morto/README.md)

*Python: Do Raciocínio à Execução* · material complementar, independente e não oficial.

</div>
""")

with open("colab/pratica-integrada/README.md", "w", encoding="utf-8") as f:
    f.write("".join(p))
print("gerado: colab/pratica-integrada/README.md")

# ---------------------------------------------------------------- gabaritos (a partir de gabaritos.py)
from gabaritos import G

def _gabarito(titulo, voltar, prefixo, nomes):
    s = f"# 🔑 {titulo}\n\n{voltar}\n\n> Tente **antes** de consultar. As respostas também são verificadas automaticamente dentro de cada notebook. Dados fictícios.\n"
    for caminho, itens in G.items():
        if not caminho.startswith(prefixo) or "/" in caminho[len(prefixo):]:
            continue
        nome = caminho.split("/")[-1]
        s += f"\n## {nomes.get(nome, nome)}\n\n[▶️ abrir no Colab]({COLAB}{caminho})\n\n"
        np_, nc = 0, 0
        for it in itens:
            if it[0] == "P":
                np_ += 1
                s += f"- 🔮 **Previsão {np_}:** `{it[1]}`\n"
            else:
                nc += 1
                s += f"\n**🛠️ Construção {nc}.** {it[2]}\n\n```python\n{it[1]}\n```\n\n"
    return s

NOMES_LAB = {"00_boas_vindas.ipynb": "00 · Boas-vindas", "01_variaveis_e_operadores.ipynb": "01 · Variáveis e operadores",
             "02_condicionais.ipynb": "02 · Condicionais", "03_repeticao.ipynb": "03 · Repetição", "04_listas.ipynb": "04 · Listas",
             "05_tuplas.ipynb": "05 · Tuplas", "06_dicionarios.ipynb": "06 · Dicionários", "07_estruturas_combinadas.ipynb": "07 · Estruturas combinadas",
             "08_portugues_para_python.ipynb": "08 · Do português ao Python", "09_aplicacoes_policiais.ipynb": "09 · Aplicações policiais",
             "10_dinamica_integradora.ipynb": "10 · 24 horas de atividade policial"}
from rio import CAPITULOS
NOMES_RIO = {c[0] + ".ipynb": f"Capítulo {i:02d} · {c[1]}" for i, c in enumerate(CAPITULOS)}

with open("colab/GABARITOS.md", "w", encoding="utf-8") as f:
    f.write(_gabarito("Gabaritos do laboratório virtual", "[🧪 Laboratório virtual](README.md) · [🏠 Início](../README.md)", "colab/", NOMES_LAB) +
            "\n---\n\nGabaritos do [Caso Rio Morto](caso-rio-morto/GABARITO.md) · Gabarito comentado da [prática integrada](pratica-integrada/README.md#etapa-10--desafio-integrador)\n")
with open("colab/caso-rio-morto/GABARITO.md", "w", encoding="utf-8") as f:
    f.write(_gabarito("Gabarito · Caso Rio Morto", "[🕵️ Caso Rio Morto](README.md) · [🧪 Laboratório virtual](../README.md)", "colab/caso-rio-morto/", NOMES_RIO))
print("gerados: colab/GABARITOS.md, colab/caso-rio-morto/GABARITO.md")

# ---------------------------------------------------------------- página do Caso Rio Morto
from rio import FICHA, PASTA as PASTA_RIO
RESUMO_CAP = [
    "Noite de 14/03/2026: o plantão registra a comunicação. Os primeiros dados viram variáveis com o tipo certo.",
    "Campos mínimos e requisições à Perícia e à Medicina Legal: `if/else`, `and`, `or`, `not` apontam pendências administrativas.",
    "A Criminalística relaciona os vestígios VST-01 a VST-06 numa lista: índices, `len`, `append`.",
    "Termos de declaração DEP-01 a DEP-04 como tuplas: registros formais que não se alteram.",
    "Diligências DIL-01 a DIL-06: contador de cumpridas e acumulador de horas, com teste de mesa.",
    "A agenda **pública** fictícia do dia (Pontos A–D) percorrida em ordem com `for horario, local in registros`.",
    "Documentos DOC-01 a DOC-08 contados por origem e por tipo com dicionários.",
    "Operação Serra Velha: materiais M-01 a M-05 com lacres, como lista de dicionários; filtros e totais por equipe.",
    "Tabela sintética do laudo do aparelho DSP-01: contar por contato e ordenar no tempo, sem extrair nada.",
    "Auto de apreensão × depósito: o que confere, o que diverge, o que falta. Coincidências viram pontos para revisão humana.",
    "Indicadores, painel e relatório de situação do IP-0062/2026-DFRM.",
]
linhas = "\n".join(
    f"| [{i:02d}]({COLAB}{PASTA_RIO}{c[0]}.ipynb) | **{c[1]}** | {RESUMO_CAP[i]} | {c[2]} | {c[3]} | [![Open in Colab]({BADGE})]({COLAB}{PASTA_RIO}{c[0]}.ipynb) |"
    for i, c in enumerate(CAPITULOS))
pagina = f"""<div align="center">

# 🕵️ Caso Rio Morto

**Um estudo de caso fictício para aprender Python do registro ao conhecimento**

[🏠 Início](../../README.md) · [🧪 Laboratório virtual](../README.md) · [🧩 Prática integrada](../pratica-integrada/README.md) · [🔑 Gabarito](GABARITO.md)

[![Abrir o índice no Colab]({BADGE})]({COLAB}{PASTA_RIO}indice.ipynb)

</div>

> ⚖️ **Caso inteiramente fictício.** Rio Morto, o Vereador X, as pessoas, as unidades, os números de procedimento e todos os dados foram **inventados** para fins educacionais. Qualquer semelhança com fatos reais é coincidência. Material **complementar, independente e não oficial**.
> Os programas **organizam, conferem, contam e comparam** registros. Eles **não** indicam autoria, suspeição ou culpabilidade e **não** substituem análise pericial, investigativa ou jurídica.

## 🎬 A história

Na noite de 14/03/2026, o **Vereador X**, do município fictício de **Rio Morto**, foi encontrado sem vida às margens da Estrada Fictícia da Serra Velha. A partir daí, plantão, cartório, investigação, inteligência, operações e polícia técnico-científica produzem **registros**.

Em 11 capítulos você vai **organizar** esses registros com Python. O objetivo **não** é resolver o caso: é mostrar como dados bem organizados apoiam o trabalho profissional, e onde termina o que o programa pode dizer.

{FICHA}
```mermaid
flowchart LR
    A[Comunicação<br/>RO-0147] --> B[Primeiras<br/>constatações] --> C[Registros da<br/>investigação] --> D[Linha do<br/>tempo]
    D --> E[Inteligência:<br/>organizar documentos] --> F[Operação<br/>Serra Velha] --> G[Dados digitais<br/>sintéticos]
    G --> H[Conectar<br/>fontes] --> I[Indicadores<br/>e relatório] --> J[Decisão<br/>humana]
```

## 📚 Capítulos

Cada capítulo é **independente**: traz os próprios dados e pode ser aberto sozinho.

| Cap. | Título | O que acontece | Conceito de Python | Grupo | Abrir |
|---|---|---|---|---|---|
{linhas}

## 🧱 As 15 etapas de cada capítulo

1 situação narrativa · 2 papel do grupo · 3 conceito · 4 pergunta · 5 dados · 6 representação visual · 7 algoritmo em português estruturado · 8 código · 9 execução · 10 experimentação com formulários · 11 explicação · 12 desafio com verificação · 13 fatos, hipóteses e lacunas · 14 conexão com o mundo dos dados · 15 encerramento.

![Registros, hipóteses, lacunas e conclusões: o programa organiza, não confirma, só aponta; a conclusão é decisão humana](assets/fatos-hipoteses-lacunas.svg)

## 👥 Modalidade em grupo

| Grupo | Capítulos principais | Entrega |
|---|---|---|
| Delegacia e plantão | 00 · 01 | registro inicial conferido |
| Investigação | 03 · 05 | termos e linha do tempo |
| Inteligência | 06 · 09 | agrupamentos e conferências |
| Operações | 07 | quantitativos da operação |
| Polícia técnico-científica | 02 · 08 | vestígios e tabela do laudo |
| Análise de dados e gestão | 04 · 10 | indicadores e relatório |

## 🔐 Identificadores usados em todo o caso

`RO-0147/2026-DFRM` · `IP-0062/2026-DFRM` · vestígios `VST-01…06` · termos `DEP-01…04` (pessoas `T-01…04`) · diligências `DIL-01…06` · documentos `DOC-01…08` · Operação Serra Velha · autos `APF-0031/2026` e `APF-0032/2026` · materiais `M-01…05` com lacres `LC-1001…1005` · aparelho `DSP-01` · laudos `LAU-CRIM`, `LAU-ML`, `LAU-PAP`.

## ⚖️ Limites do caso

- Nada aqui ensina vigilância, interceptação, acesso a dispositivos, planejamento tático ou rastreamento de pessoas.
- A agenda do capítulo 05 é **pública e fictícia**; a tabela do capítulo 08 **já vem pronta** de um laudo fictício, produzido com autorização judicial fictícia.
- **Coincidência entre registros não comprova autoria, presença ou culpabilidade.**
- Nenhuma descrição gráfica de violência.

---

<div align="center">

[🧪 Laboratório virtual](../README.md) · [🧩 Prática integrada](../pratica-integrada/README.md) · [🔑 Gabarito](GABARITO.md)

</div>
"""
with open("colab/caso-rio-morto/README.md", "w", encoding="utf-8") as f:
    f.write(pagina)
print("gerado: colab/caso-rio-morto/README.md")
