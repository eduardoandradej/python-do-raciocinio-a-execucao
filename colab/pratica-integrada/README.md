<div align="center">

# Python: Do Raciocínio à Execução

### 🧩 Atividade prática integrada ao contexto policial

[🏠 Início](../../README.md) · [🧪 Laboratório virtual](../README.md) · [🟦 Parte 1](../../PARTE_1.md) · [🟩 Parte 2](../../PARTE_2.md) · [🕵️ Caso Rio Morto](../caso-rio-morto/README.md)

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/pratica-integrada/pratica_integrada.ipynb)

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
| [**Notebook no Colab**](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/pratica-integrada/pratica_integrada.ipynb) | executar, mudar valores nos formulários, acompanhar cada volta do `for`, resolver os desafios com verificação automática |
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

---

## Etapa 01 · Uma ocorrência no início do plantão

`👥 Delegacia e plantão` · [▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/pratica-integrada/pratica_integrada.ipynb)

**🎬 Contexto.** A delegacia registra a comunicação inicial. Há poucos dados, e a identificação formal ainda depende da Papiloscopia.

**❓ Problema.** Como representar essas informações em um programa?

**🧱 Por que esta estrutura?** Cada informação é uma **variável**: um nome ligado a um valor. O tipo acompanha o valor: texto (`str`), número inteiro (`int`), verdadeiro ou falso (`bool`).

<details><summary><b>📝 Algoritmo em português estruturado</b></summary>

```text
registro = "RO-0147/2026-DFRM"
vitimas = 1
identificacao_confirmada = Falso
escreva(registro, vitimas, identificacao_confirmada)
escreva(tipo(vitimas))
```

</details>

> 🔮 **Antes de ler o resultado, preveja.**

```python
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
```

**Resultado:**

```text
RO-0147/2026-DFRM
Rio Morto
Homicídio
1
False
False
```

```python
print(type(registro))
print(type(vitimas))
print(type(identificacao_confirmada))
```

**Resultado:**

```text
<class 'str'>
<class 'int'>
<class 'bool'>
```

**💬 Interpretação.**

Quantidade de pessoas é contagem (`int`); situações sim/não são `bool`; identificadores são texto. No Colab, cartões mostram **nome → valor → tipo** e um formulário permite mudar os valores.

---

## Etapa 02 · O atendimento ao local e os primeiros registros

`👥 Criminalística · Papiloscopia · Medicina Legal` · [▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/pratica-integrada/pratica_integrada.ipynb)

**🎬 Contexto.** Criminalística, Papiloscopia e Medicina Legal atuam em suas competências. Materiais são registrados e encaminhados para exames.

**❓ Problema.** Como guardar vários elementos relacionados em **uma única** variável?

**🧱 Por que esta estrutura?** A **lista** mantém a ordem de registro, cresce com `append` e é consultada por **índice** (começa em 0).

<details><summary><b>📝 Algoritmo em português estruturado</b></summary>

```text
materiais = ["Aparelho celular", "Documento", ...]
escreva(tamanho(materiais))
escreva(materiais[0])
materiais.adicionar("Dispositivo de armazenamento")
para material em materiais:
    escreva(material)
```

</details>

> 🔮 **Antes de ler o resultado, preveja.**

```python
materiais = ["Aparelho celular", "Documento", "Fragmento de tecido", "Amostra biológica", "Impressão papilar"]

print(len(materiais))
print(materiais[0])
print(materiais[2])
```

**Resultado:**

```text
5
Aparelho celular
Fragmento de tecido
```

```python
materiais.append("Dispositivo de armazenamento")
for material in materiais:
    print("-", material)
print(len(materiais), "materiais")
```

**Resultado:**

```text
- Aparelho celular
- Documento
- Fragmento de tecido
- Amostra biológica
- Impressão papilar
- Dispositivo de armazenamento
6 materiais
```

**💬 Interpretação.**

| Índice 0 | Índice 1 | Índice 2 | Índice 3 | Índice 4 | Índice 5 |
|---|---|---|---|---|---|
| Celular | Documento | Tecido | Amostra | Impressão | Dispositivo |

O nome do material é só um rótulo: o que ele significa cabe ao laudo.

---

## Etapa 03 · A investigação começa a ganhar volume

`👥 Investigação` · [▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/pratica-integrada/pratica_integrada.ipynb)

**🎬 Contexto.** Depoimentos, relatórios e laudos passam a integrar o inquérito IP-0062/2026-DFRM. A autoridade policial pede uma consolidação quantitativa.

**❓ Problema.** Quantos documentos foram recebidos? Quantos de cada categoria?

**🧱 Por que esta estrutura?** Um **contador** responde "quantos de um tipo"; um **dicionário de contagem** (categoria → quantidade) responde "quantos de cada tipo" de uma vez.

<details><summary><b>📝 Algoritmo em português estruturado</b></summary>

```text
contagem = {}
para documento em documentos:
    se documento em contagem:
        contagem[documento] = contagem[documento] + 1
    senão:
        contagem[documento] = 1
```

</details>

> 🔮 **Antes de ler o resultado, preveja.**

```python
documentos = ["Depoimento", "Relatório", "Depoimento", "Laudo", "Relatório", "Depoimento", "Laudo"]

total_depoimentos = 0
for documento in documentos:
    if documento == "Depoimento":
        total_depoimentos += 1
print(len(documentos), "documentos;", total_depoimentos, "depoimentos")
```

**Resultado:**

```text
7 documentos; 3 depoimentos
```

```python
contagem = {}
for documento in documentos:
    if documento in contagem:
        contagem[documento] += 1
    else:
        contagem[documento] = 1
    print("leu", documento, "->", contagem)
```

**Resultado:**

```text
leu Depoimento -> {'Depoimento': 1}
leu Relatório -> {'Depoimento': 1, 'Relatório': 1}
leu Depoimento -> {'Depoimento': 2, 'Relatório': 1}
leu Laudo -> {'Depoimento': 2, 'Relatório': 1, 'Laudo': 1}
leu Relatório -> {'Depoimento': 2, 'Relatório': 2, 'Laudo': 1}
leu Depoimento -> {'Depoimento': 3, 'Relatório': 2, 'Laudo': 1}
leu Laudo -> {'Depoimento': 3, 'Relatório': 2, 'Laudo': 2}
```

**💬 Interpretação.**

Cada volta lê um documento e atualiza **uma** chave. No Colab, uma tabela mostra o dicionário volta a volta e um gráfico de barras mostra o resultado.

---

## Etapa 04 · A participação da inteligência policial

`👥 Inteligência` · [▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/pratica-integrada/pratica_integrada.ipynb)

**🎬 Contexto.** A inteligência disponibiliza **registros temporais previamente documentados**, ligados a pontos **simbólicos** (A, B, C, D), sem correspondência com locais ou pessoas reais.

**❓ Problema.** Como organizar os registros em ordem cronológica sem desfazer cada par horário–local?

**🧱 Por que esta estrutura?** Cada registro é **fixo** (horário e local andam juntos): **tupla**. O conjunto pode crescer: **lista** de tuplas. O `for` **desempacota** cada tupla em duas variáveis.

<details><summary><b>📝 Algoritmo em português estruturado</b></summary>

```text
contador = 0
para horario, local em registros:
    contador = contador + 1
    escreva(contador, horario, local)
```

</details>

> 🔮 **Antes de ler o resultado, preveja.**

```python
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
```

**Resultado:**

```text
1 08:00 Ponto A
2 09:30 Ponto B
3 11:20 Ponto C
4 14:10 Ponto D
```

**💬 Interpretação.**

| Volta | Tupla processada | `contador` |
|---|---|---|
| 1 | `("08:00", "Ponto A")` | 1 |
| 2 | `("09:30", "Ponto B")` | 2 |
| 3 | `("11:20", "Ponto C")` | 3 |
| 4 | `("14:10", "Ponto D")` | 4 |

No Colab, um controle deslizante escolhe a volta e destaca a tupla processada. Tentar alterar uma tupla gera `TypeError`. ⚠️ Registros temporais mostram **o que foi documentado**: não comprovam presença nem autoria.

---

## Etapa 05 · Os desdobramentos da investigação

`👥 Operações` · [▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/pratica-integrada/pratica_integrada.ipynb)

**🎬 Contexto.** Novas diligências, com mandados expedidos pela Justiça, resultam em apreensões. A delegacia consolida os quantitativos registrados pelas equipes.

**❓ Problema.** Como guardar quantidades **com o nome** de cada categoria e somá-las?

**🧱 Por que esta estrutura?** O **dicionário** liga **chave → valor**: buscamos pela categoria, não pela posição. `values()` entrega só as quantidades para o **acumulador**.

<details><summary><b>📝 Algoritmo em português estruturado</b></summary>

```text
total = 0
para quantidade em apreensoes.valores():
    total = total + quantidade
escreva(total)
```

</details>

> 🔮 **Antes de ler o resultado, preveja.**

```python
apreensoes = {
    "celulares": 8,
    "computadores": 2,
    "porcoes": 35,
    "documentos": 12,
    "dispositivos": 3,
}

print(apreensoes["celulares"])
for material, quantidade in apreensoes.items():
    print(material, quantidade, type(quantidade).__name__)
```

**Resultado:**

```text
8
celulares 8 int
computadores 2 int
porcoes 35 int
documentos 12 int
dispositivos 3 int
```

```python
total = 0
for quantidade in apreensoes.values():
    total += quantidade
print(total)
```

**Resultado:**

```text
60
```

**💬 Interpretação.**

| Chave | Valor | Tipo |
|---|---:|---|
| celulares | 8 | int |
| computadores | 2 | int |
| porcoes | 35 | int |
| documentos | 12 | int |
| dispositivos | 3 | int |

📏 O total é apenas a **soma de unidades** de categorias diferentes: não representa massa de substâncias, valor econômico nem gravidade criminal.

---

## Etapa 06 · Os registros de prisão em flagrante

`👥 Delegacia e plantão` · [▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/pratica-integrada/pratica_integrada.ipynb)

**🎬 Contexto.** São formalizados autos de prisão em flagrante. O plantão acompanha a **organização administrativa**: alguns documentos chegaram, outros aguardam complementação.

**❓ Problema.** Quais registros têm pendências documentais cadastradas?

**🧱 Por que esta estrutura?** Cada auto é um **dicionário** (campos com nome); o conjunto é uma **lista de dicionários**. Filtrar = `for` + `if`.

<details><summary><b>📝 Algoritmo em português estruturado</b></summary>

```text
para flagrante em flagrantes:
    se flagrante["documentos_pendentes"] > 0:
        escreva(flagrante["id"], flagrante["documentos_pendentes"])
```

</details>

> 🔮 **Antes de ler o resultado, preveja.**

```python
flagrantes = [
    {
    "id": "APF-0031/2026",
    "documentos_recebidos": 8,
    "documentos_pendentes": 0,
},
    {
    "id": "APF-0032/2026",
    "documentos_recebidos": 6,
    "documentos_pendentes": 2,
},
    {
    "id": "APF-0033/2026",
    "documentos_recebidos": 7,
    "documentos_pendentes": 1,
},
]

total_pendencias = 0
for flagrante in flagrantes:
    if flagrante["documentos_pendentes"] > 0:
        print(flagrante["id"], flagrante["documentos_pendentes"])
    total_pendencias += flagrante["documentos_pendentes"]
print("Total de pendências:", total_pendencias)
```

**Resultado:**

```text
APF-0032/2026 2
APF-0033/2026 1
Total de pendências: 3
```

**💬 Interpretação.**

No Colab, uma lista de seleção filtra **todos**, **sem** ou **com** pendências cadastradas. ⚖️ Ausência de pendência administrativa **não** diz nada sobre a validade jurídica da prisão.

---

## Etapa 07 · Os dispositivos móveis e os dados digitais

`👥 Dados digitais · Criminalística` · [▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/pratica-integrada/pratica_integrada.ipynb)

**🎬 Contexto.** Dispositivos apreendidos passam por **exames autorizados judicialmente**; relatórios técnicos chegam com quantitativos, e informações de redes sociais **já documentadas** são incorporadas. Aqui tudo é **sintético**: não há extração, consulta a perfis ou acesso a aparelhos.

**❓ Problema.** Como consolidar os quantitativos dos relatórios?

**🧱 Por que esta estrutura?** Três **acumuladores** no mesmo `for` sobre a lista de dicionários; um campo `bool` (`documentado`) serve de filtro direto no `if`.

<details><summary><b>📝 Algoritmo em português estruturado</b></summary>

```text
para dispositivo em dados_digitais:
    total_mensagens = total_mensagens + dispositivo["mensagens"]
    ...
```

</details>

> 🔮 **Antes de ler o resultado, preveja.**

```python
dados_digitais = [
    {
    "dispositivo": "CEL-001",
    "mensagens": 320,
    "imagens": 85,
    "videos": 12,
},
    {
    "dispositivo": "CEL-002",
    "mensagens": 580,
    "imagens": 140,
    "videos": 28,
},
    {
    "dispositivo": "CEL-003",
    "mensagens": 210,
    "imagens": 65,
    "videos": 7,
},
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
print("Vídeos:", total_videos)
```

**Resultado:**

```text
Mensagens: 1110
Imagens: 290
Vídeos: 47
```

```python
redes_sociais = [
    {"id": "RS-001", "categoria": "Publicação", "documentado": True},
    {"id": "RS-002", "categoria": "Imagem", "documentado": True},
    {"id": "RS-003", "categoria": "Vídeo", "documentado": False},
]

for registro in redes_sociais:
    if registro["documentado"]:
        print(registro["id"], registro["categoria"])
```

**Resultado:**

```text
RS-001 Publicação
RS-002 Imagem
```

**💬 Interpretação.**

🧠 Mais de mil mensagens **não** significam mais informação relevante. Quantidade é volume; relevância depende de **análise profissional e de contexto**.

---

## Etapa 08 · A gestão dos procedimentos policiais

`👥 Investigação · Gestão` · [▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/pratica-integrada/pratica_integrada.ipynb)

**🎬 Contexto.** Inquérito, flagrantes, relatórios e exames passam a ser acompanhados pela delegacia: alguns concluídos, outros em andamento ou pendentes.

**❓ Problema.** Como acompanhar o andamento administrativo por situação?

**🧱 Por que esta estrutura?** Filtrar pela chave `situacao` e **agrupar** com um dicionário de contagem.

<details><summary><b>📝 Algoritmo em português estruturado</b></summary>

```text
situacoes = {}
para procedimento em procedimentos:
    situacao = procedimento["situacao"]
    se situacao em situacoes: situacoes[situacao] = situacoes[situacao] + 1
    senão: situacoes[situacao] = 1
```

</details>

> 🔮 **Antes de ler o resultado, preveja.**

```python
procedimentos = [
    {"id": "PROC-001", "tipo": "Inquérito", "situacao": "Em andamento"},
    {"id": "PROC-002", "tipo": "Flagrante", "situacao": "Formalizado"},
    {"id": "PROC-003", "tipo": "Flagrante", "situacao": "Formalizado"},
    {"id": "PROC-004", "tipo": "Relatório", "situacao": "Pendente"},
    {"id": "PROC-005", "tipo": "Exame", "situacao": "Pendente"},
]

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
```

**Resultado:**

```text
PROC-004 Relatório
PROC-005 Exame
{'Em andamento': 1, 'Formalizado': 2, 'Pendente': 2}
```

**💬 Interpretação.**

No Colab, uma lista de seleção filtra por situação e mostra quantos registros atendem ao filtro, com tabela e gráfico.

---

## Etapa 09 · Integrando as informações

`👥 Todos os grupos` · [▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/pratica-integrada/pratica_integrada.ipynb)

**🎬 Contexto.** A autoridade policial reúne as equipes. Cada setor apresenta o que produziu.

**❓ Problema.** Como consolidar tudo em uma estrutura, **calculando** os números a partir das etapas anteriores?

**🧱 Por que esta estrutura?** Um **dicionário aninhado**: setor → (categoria → quantidade). É chave → valor, um nível acima. Nada é digitado à mão: cada número vem dos registros.

<details><summary><b>📝 Algoritmo em português estruturado</b></summary>

```text
para setor, informacoes em resumo.itens():
    escreva("SETOR:", setor)
    para categoria, quantidade em informacoes.itens():
        escreva(categoria, quantidade)
```

</details>

> 🔮 **Antes de ler o resultado, preveja.**

```python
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
```

**Resultado:**

```text
SETOR: delegacia
   procedimentos 5
   flagrantes 3
SETOR: investigacao
   depoimentos 3
   relatorios 2
SETOR: inteligencia
   registros_temporais 4
SETOR: operacoes
   unidades_apreendidas 60
SETOR: policia_tecnico_cientifica
   laudos_recebidos 2
   materiais_do_local 6
SETOR: dados_digitais
   mensagens 1110
   imagens 290
   videos 47
```

**💬 Interpretação.**

```mermaid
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

No Colab, o mesmo fluxo é desenhado pela célula de infraestrutura (sem depender de Mermaid).

---

## Etapa 10 · Desafio integrador

`👥 Análise de dados e gestão (com todos)` · [▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/pratica-integrada/pratica_integrada.ipynb)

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

No notebook, cada desafio tem uma **pista gradual** (que só aparece quando você clica) e uma célula ✅ confere a nova consolidação. O **gabarito comentado** fica em um notebook separado: [![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/pratica-integrada/gabarito_pratica_integrada.ipynb) — tente antes de abrir.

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
