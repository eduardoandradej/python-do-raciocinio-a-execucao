# Gera a página única do GitHub (colab/README.md) e o gabarito (colab/GABARITO.md).
# Os blocos "Resultado" são produzidos EXECUTANDO o mesmo código dos notebooks.
#   python3 colab/ferramentas/gerar_paginas.py   (a partir da raiz)
import io, os, sys, contextlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from trilha import CAPS, NOTEBOOKS, NOMES_MOD, DESAFIOS, COLAB
from gabaritos import G
from aprenda import A as APRENDA
from guia import COMO_USAR, O_QUE_E, bloco_relembre, bloco_comentado
from comentar import comentar

BADGE = "https://colab.research.google.com/assets/colab-badge.svg"
URL = lambda nome: f"{COLAB}colab/{nome}.ipynb"

def executar(codigo, ns):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(codigo, ns)
    return buf.getvalue().rstrip()

def mods_links(mods):
    return " · ".join(f"[{m} · {NOMES_MOD[m]}](../{p}/README.md)" for m, p in mods)

def ancora(i):
    import re   # como o GitHub: minúsculas, sem pontuação, espaço vira hífen
    return f"#capítulo-{i:02d}--" + re.sub(r"[^\w\- ]", "", CAPS[i][1].lower()).replace(" ", "-")

p = []
mapa = "\n".join(f"| [{i:02d}]({ancora(i)}) | {c[1]} | {c[2]} | {mods_links(c[3])} | [![Open in Colab]({BADGE})]({URL(c[0])}) |" for i, c in enumerate(CAPS))
p.append(f"""<div align="center">

# 🕵️ Caso Lago Feio · laboratório virtual no Colab

**Python: Do Raciocínio à Execução** · uma só história, do registro ao conhecimento

[🏠 Início](../README.md) · [🟦 Parte 1](../PARTE_1.md) · [🟩 Parte 2](../PARTE_2.md) · [🔑 Gabarito](GABARITO.md)

[![Começar no Colab]({BADGE})]({URL(CAPS[0][0])})

</div>

> ⚖️ **Material complementar, independente e não oficial.** História **inteiramente fictícia**: Lago Feio, o Prefeito X, as unidades, os identificadores e todos os dados foram inventados; resultados de exames digitais e de inteligência são **conjuntos sintéticos**. Os programas organizam, conferem, contam e comparam registros. **Não** indicam autoria, suspeição ou culpabilidade, **não** avaliam a validade jurídica de atos e **não** substituem análise pericial, investigativa ou jurídica. Veja o [aviso de independência](../DISCLAIMER.md).

## 🎬 A história

Quarta-feira, 14/10/2026, 06:10. A **Delegacia Fictícia de Lago Feio (DFLF)** recebe a comunicação de que o **Prefeito X**, do município fictício de **Lago Feio**, foi encontrado sem vida na ciclovia da **Avenida Beira-Lago**, logo no início da manhã, com indícios de morte violenta. Plantão, Investigação, Inteligência, Operações, Criminalística, Papiloscopia e Medicina Legal passam a produzir **registros**: documentos, vestígios, termos, apreensões, autos de prisão em flagrante, relatórios digitais.

A cada capítulo a história avança **e** um novo conceito de Python aparece, exatamente o do módulo que você estudou no GitHub. A necessidade vem antes do comando: primeiro o problema da equipe, depois a estrutura que o resolve.

> A história **não** termina com a solução do caso. Termina com você sabendo organizar, processar, relacionar e interpretar informações com Python.

![Percurso da trilha: doze capítulos, cada um com o conceito de Python e o módulo do GitHub correspondentes](assets/percurso-da-trilha.svg)

## 🗺️ A trilha

| Cap. | Na história | Em Python | Módulo no GitHub | Abrir |
|---|---|---|---|---|
{mapa}

## 🏫 Três ambientes, um mesmo aprendizado

![GitHub para compreender o conceito, Colab para observar o comportamento, Ubuntu para escrever; três níveis de autonomia](assets/tres-ambientes.svg)

## 🧭 Como usar esta trilha

{COMO_USAR}
**Na prática, no Colab:**

1. Estude o módulo no GitHub (coluna "Módulo" acima). No fim de cada módulo há o link para o capítulo correspondente.
2. Abra o capítulo no Colab (botão **Open in Colab**) e faça **Arquivo → Salvar uma cópia no Drive**: você trabalha na sua cópia.
3. Execute primeiro a célula **🔧 Infraestrutura didática** (ela só desenha cartões, tabelas e gráficos e não é conteúdo da aula). Depois siga as células **em ordem**.
4. Em cada código: **Prever → Executar → Observar → Explicar → Modificar**. Escreva a previsão no formulário 🔮 e confira.
5. Sem Colab? Esta página mostra o código **e** o resultado de cada capítulo, e qualquer trecho roda no seu Ubuntu com `python3`.
6. Abaixo de cada código há três blocos recolhidos: **▶️ Resultado** (abra só depois de prever), **📘 Aprenda sobre** (o que cada parte representa) e **💬 Código comentado** (o mesmo código com um comentário por linha).

## 🧭 O que é o quê

{O_QUE_E}
| 👀 Acompanhar | 🧪 Experimentar | 🛠️ Construir |
|---|---|---|
| ler, **prever** e executar o código pronto | mudar valores nos **formulários** e observar | completar uma célula e **verificar** automaticamente |

**👥 Em grupo (opcional):** todos trabalham na **mesma** história; cada capítulo destaca um grupo (Delegacia e plantão, Investigação, Inteligência, Operações, Criminalística, Medicina Legal, Papiloscopia, Dados digitais, Análise de dados e gestão). No capítulo 10, os resultados são consolidados. Vale assumir uma perspectiva diferente da sua carreira.

```mermaid
flowchart LR
    A[Acontecimento policial] --> B[Produção de dados] --> C[Problema] --> D[Estrutura]
    D --> E[Raciocínio lógico] --> F[Python] --> G[Execução] --> H[Interpretação]
```
""")

for i, (nome, f) in enumerate(list(NOTEBOOKS.items())[:len(CAPS)]):
    n = f()
    c = CAPS[i]
    s = f"\n---\n\n## Capítulo {i:02d} · {c[1]}\n\n"
    s += f"`👥 {c[4]}` · `🐍 {c[2]}` · 📚 {mods_links(c[3])} · [![Open in Colab]({BADGE})]({URL(nome)})\n\n"
    s += n.meta["historia"] + f"\n\n**❓ Problema:** {n.meta['problema']}\n\n"
    s += bloco_relembre(i) + "\n\n"
    ns = {}
    for j, (tipo, codigo) in enumerate(n.pagina):
        saida = executar(codigo, ns)
        s += f"```python\n{codigo}\n```\n\n"
        if saida:
            s += f"<details><summary><b>▶️ Resultado</b> (preveja antes de abrir)</summary>\n\n```text\n{saida}\n```\n\n</details>\n\n"
        titulo, texto = APRENDA[(i, j)]
        s += f"<details><summary><b>📘 Aprenda sobre: {titulo}</b> (o que cada parte do código representa)</summary>\n\n{texto}\n\n</details>\n\n"
        s += bloco_comentado(comentar(codigo)) + "\n\n"
    s += (f"| 🧾 Registros documentados | Hipóteses | Lacunas |\n|---|---|---|\n| {n.meta['fatos']} | {n.meta['hipoteses']} | {n.meta['lacunas']} |\n\n"
          f"**🔗 Ponte com os dados:** {n.meta['ponte']}\n")
    if i == 6:
        s += "\n![Registros, hipóteses, lacunas e conclusões: o programa organiza, não confirma, só aponta; a conclusão é decisão humana](assets/fatos-hipoteses-lacunas.svg)\n"
    if i == 10:
        tab = "\n".join(f"| {k} | {d} |" for k, (d, _) in enumerate(DESAFIOS, 1))
        s += f"""
### 🛠️ Desafio integrador

Novas informações chegam: documentos, materiais, um exame concluído, um registro temporal, um relatório digital e pendências resolvidas. No notebook, cada desafio tem **pista gradual** e uma célula ✅ confere a nova consolidação.

| # | Desafio |
|---|---|
{tab}

Gabarito comentado: [![Open in Colab]({BADGE})]({URL("gabarito_desafio_integrador")}) — tente antes de abrir.

```mermaid
flowchart TD
    A[Delegacia] --> G[Informações integradas]
    B[Investigação] --> G
    C[Inteligência] --> G
    D[Operações] --> G
    E[Polícia técnico-científica] --> G
    F[Dados digitais] --> G
    G --> H[Processamento em Python]
    H --> I[Organização] & J[Conferência] & K[Contagem] & L[Agrupamento]
    I & J & K & L --> M[Relatório consolidado]
    M --> N[Interpretação profissional]
```
"""
    p.append(s)

p.append(f"""
---

## 🔗 Do dado à decisão: ponte com o MBA

| Fundamento praticado | Cap. | Aplicação futura |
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

```mermaid
flowchart LR
    A[Dados brutos] --> B[Dados estruturados] --> C[Processamento] --> D[Informação] --> E[Conhecimento] --> F[Apoio à decisão]
```

> Regras programadas (`if`, contagens) **não são inteligência artificial**. São a base sobre a qual dados confiáveis são construídos.

## 🔐 Identificadores do caso

`RO-0147/2026-DFLF` · `IP-0062/2026-DFLF` · vestígios `VST-01…06` · termos `DEP-01…04` · Operação Serra Velha · lacres `LC-1001…1005` · autos `APF-0031/2026` a `APF-0033/2026` · dispositivos `CEL-001…003` · procedimentos `PROC-001…006` · laudos `LAU-CRIM`, `LAU-ML`, `LAU-PAP`. Os dados do capítulo 10 também estão em [`dados/caso_lago_feio.json`](dados/caso_lago_feio.json).

## ⚖️ Limites

- Nada aqui ensina vigilância, interceptação, acesso a dispositivos, planejamento tático ou rastreamento de pessoas.
- A agenda do capítulo 05 é **pública e fictícia**; os relatórios digitais do capítulo 07 **já chegam prontos** e são sintéticos.
- **Coincidência entre registros não comprova autoria, presença ou culpabilidade.**
- Nenhuma descrição gráfica de violência. O conteúdo usa só o que foi visto no curso: funções próprias só a partir do capítulo 11 (módulo 14); sem classes, Pandas, NumPy, bancos de dados, APIs ou modelos de IA. Gráficos e tabelas formatadas ficam na célula de infraestrutura.

## 🛠️ Para quem mantém o material

Notebooks e páginas são **gerados** por `colab/ferramentas/` (não edite os `.ipynb` à mão):

```bash
python3 colab/ferramentas/gerar_notebooks.py
```

```bash
python3 colab/ferramentas/gerar_paginas.py
```

Validação e o que **não** foi testado: [VALIDACAO.md](VALIDACAO.md).

---

<div align="center">

[🏠 Início](../README.md) · [🟦 Parte 1](../PARTE_1.md) · [🟩 Parte 2](../PARTE_2.md) · [🔑 Gabarito](GABARITO.md) · [▶️ Começar no Colab]({URL(CAPS[0][0])})

</div>
""")
with open("colab/README.md", "w", encoding="utf-8") as f:
    f.write("".join(p))
print("gerado: colab/README.md")

# ---------------------------------------------------------------- gabarito
g = ["# 🔑 Gabarito · Caso Lago Feio\n\n[🕵️ Caso Lago Feio](README.md) · [🏠 Início](../README.md)\n\n"
     "> Tente **antes** de consultar. As respostas também são verificadas automaticamente dentro de cada notebook.\n"]
for i, c in enumerate(CAPS):
    itens = G.get(f"colab/{c[0]}.ipynb", [])
    g.append(f"\n## Capítulo {i:02d} · {c[1]}\n\n[▶️ abrir no Colab]({URL(c[0])})\n\n")
    np_, nc = 0, 0
    for it in itens:
        if it[0] == "P":
            np_ += 1
            g.append(f"- 🔮 **Previsão {np_}:** `{it[1]}`\n")
        else:
            nc += 1
            g.append(f"\n**🛠️ Construção {nc}.** {it[2]}\n\n```python\n{it[1]}\n```\n")
g.append(f"\n## Desafio integrador\n\nGabarito comentado em notebook: [![Open in Colab]({BADGE})]({URL('gabarito_desafio_integrador')})\n")
with open("colab/GABARITO.md", "w", encoding="utf-8") as f:
    f.write("".join(g))
print("gerado: colab/GABARITO.md")
