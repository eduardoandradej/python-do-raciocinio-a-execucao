<div align="center">

[🏠 Início](../README.md) · [🟦 Parte 1](../PARTE_1.md) · [← 05 Lógica e condicionais](../05-logica-e-condicionais/README.md) · **06 Aplicações práticas** · [07 Dados e IA →](../07-conexao-com-dados-e-ia/README.md) · [🕵️ Colab: cap. 09](../colab/README.md#capítulo-09--as-24-horas-da-delegacia)

`🟨🟨🟨🟨🟨🟨🟨⬜ módulo 06 de 08`

</div>

# 06 · Aplicações práticas

> **Objetivo:** transformar conferências e cálculos da rotina em programas curtos, e perceber que o programa **organiza**, enquanto **o profissional decide**.

![Inteligência, operacional, perícia e gestão como exemplos fictícios](../assets/diagramas/11-contextos.svg)

| Programa | Área | Na aula | Conceitos |
|---|---|---|---|
| [inteligencia.py](inteligencia.py) | Inteligência | ⭐ **Principal A** | `str`, `strip()`, `and`, `not` |
| [gestao.py](gestao.py) | Gestão | ⭐ **Principal B** | `input()`, `int()`, operadores, `elif` |
| [operacional.py](operacional.py) | Operacional | complementar | `bool`, `and`, `elif` |
| [pericia.py](pericia.py) | Perícia Criminal | complementar | `bool`, `and`, `not` |

> 🛡️ Todos os dados são **fictícios**. Os programas fazem **conferência administrativa e de preenchimento**. Não implementam decisões sobre abordagem, suspeição, culpabilidade, uso da força, diagnóstico ou conclusões periciais, e nenhuma saída substitui avaliação humana ou protocolo institucional.

---

## ⭐ A · Inteligência — o registro está completo?

| Etapa | Conteúdo |
|---|---|
| **Problema** | Um registro fictício chegou para análise. Antes de analisar o conteúdo, é preciso saber se os campos básicos foram preenchidos. |
| **Raciocínio humano** | "Tem identificador? Tem fonte? Tem data? Se tiver tudo, sigo para a análise. Se faltar algo, peço complementação e digo o que falta." |
| **Variáveis** | `identificador`, `fonte`, `data`, todas do tipo `str` |
| **Regra** | os três campos preenchidos → revisar conteúdo; senão → complementação, listando o que falta |

```mermaid
flowchart TD
    A[Registro fictício] --> B{identificador, fonte<br/>e data preenchidos?}
    B -->|Sim| C[Campos preenchidos;<br/>revisar conteúdo]
    B -->|Não| D[Solicitar complementação]
    D --> E[Listar campos faltantes]
    C --> F([Análise do profissional])
    E --> F
```

<details open>
<summary>🐍 Código completo · <a href="inteligencia.py"><code>inteligencia.py</code></a></summary>

```python
# Módulo 06 — Inteligência: qualidade do preenchimento de um registro
# DEMONSTRAÇÃO PRINCIPAL A
#     python3 06-aplicacoes-praticas/inteligencia.py
#
# Registro fictício. O programa verifica se os campos estão PREENCHIDOS.
# A presença de um campo não comprova veracidade, credibilidade ou relevância:
# isso continua sendo avaliação do profissional.

# ===== DADOS FICTÍCIOS — altere aqui =====
identificador = "TREINO-001"
fonte = ""                 # vazio = não preenchido
data = "2026-12-01"
# =========================================

# strip() remove espaços nas pontas: "   " vira "" (vazio).
# Um texto vazio vale False numa condição; um texto com conteúdo vale True.
if identificador.strip() and fonte.strip() and data.strip():
    print("Campos preenchidos; revisar conteúdo.")
else:
    print("Solicitar complementação do registro.")
    if not identificador.strip():
        print("- falta: identificador")
    if not fonte.strip():
        print("- falta: fonte")
    if not data.strip():
        print("- falta: data")
```

</details>

```bash
python3 06-aplicacoes-praticas/inteligencia.py
```

> 🤔 **Preveja:** `fonte` está vazia. O que aparece?

<details>
<summary>👀 Resultado esperado</summary>

```text
Solicitar complementação do registro.
- falta: fonte
```

</details>

> ✏️ **Ao vivo:** preencha `fonte = "Registro de treinamento"` e execute de novo.
>
> <details><summary>👀 Depois da alteração</summary>
>
> ```text
> Campos preenchidos; revisar conteúdo.
> ```
>
> </details>
>
> **E se** `fonte = "   "` (só espaços)? O `strip()` remove os espaços, o texto fica vazio, e o programa pede complementação de novo.

**Explicação:** um texto vazio vale `False` numa condição, e um texto com conteúdo vale `True`. O `and` exige que os três sejam verdadeiros. Repare: o programa confere **presença**, não **veracidade**. Avaliar a fonte continua sendo trabalho do analista.

---

## ⭐ B · Gestão — quantas demandas ficaram pendentes?

| Etapa | Conteúdo |
|---|---|
| **Problema** | Ao fim do período, a chefia quer saber quantas demandas ficaram pendentes e um retrato do volume. |
| **Raciocínio humano** | "Recebemos tantas, concluímos tantas. Os números fazem sentido? Quanto falta? É pouco ou muito?" |
| **Variáveis** | `recebidos`, `concluidos` (digitados → `int`), `pendencias` |
| **Regras** | números inválidos → avisar; concluídos > recebidos ou negativos → incoerente; senão calcular e classificar (0 / até 5 / mais de 5) |

![Entrada, processamento e saída no programa de gestão](../assets/diagramas/entrada-processamento-saida.svg)

```mermaid
flowchart TD
    A[Digitar recebidos e concluídos] --> B{São números inteiros?}
    B -->|Não| C[Informe números inteiros.]
    B -->|Sim| D{0 <= concluídos <= recebidos?}
    D -->|Não| E[Contagens incoerentes.]
    D -->|Sim| F[Calcular pendências e percentual]
    F --> G{pendências == 0?}
    G -->|Sim| H[Nenhuma pendência.]
    G -->|Não| I{pendências <= 5?}
    I -->|Sim| J[Até cinco pendências.]
    I -->|Não| K[Mais de cinco pendências.]
```

<details open>
<summary>🐍 Código completo · <a href="gestao.py"><code>gestao.py</code></a></summary>

```python
# Módulo 06 — Gestão: pendências com entrada de dados
# DEMONSTRAÇÃO PRINCIPAL B
#     python3 06-aplicacoes-praticas/gestao.py
#
# Novidades:
#   input()  -> lê o que a pessoa digita; o resultado é sempre TEXTO (str)
#   int()    -> converte o texto para número inteiro
#   try/except ValueError -> se a conversão falhar (ex.: "abc"), mostra uma
#                            mensagem em vez de interromper o programa com erro
# Os limites (0 e 5) são apenas didáticos.

try:
    recebidos = int(input("Demandas recebidas: "))
    concluidos = int(input("Demandas concluídas: "))
except ValueError:
    print("Informe números inteiros.")
else:
    # Coerência: nada negativo e não é possível concluir mais do que foi recebido.
    if not 0 <= concluidos <= recebidos:
        print("Contagens incoerentes.")
    else:
        pendencias = recebidos - concluidos
        print("Pendências:", pendencias)
        if recebidos > 0:
            print("Concluído:", round(concluidos / recebidos * 100, 1), "%")

        if pendencias == 0:
            print("Nenhuma pendência.")
        elif pendencias <= 5:
            print("Até cinco pendências.")
        else:
            print("Mais de cinco pendências.")
```

</details>

> 🆕 **Novidades:** `input()` mostra uma pergunta e devolve **o que foi digitado, sempre como texto**. Por isso usamos `int()`. Se a pessoa digitar `abc`, a conversão falha com um `ValueError`. O `try/except` captura essa falha e mostra uma mensagem amigável, em vez de encerrar com erro.

```bash
python3 06-aplicacoes-praticas/gestao.py
```

> 🤔 **Preveja cada entrada antes de digitar:**

| Recebidas | Concluídas | Saída esperada |
|---|---|---|
| `20` | `15` | `Pendências: 5` · `Concluído: 75.0 %` · `Até cinco pendências.` |
| `20` | `20` | `Pendências: 0` · `Concluído: 100.0 %` · `Nenhuma pendência.` |
| `20` | `10` | `Pendências: 10` · `Concluído: 50.0 %` · `Mais de cinco pendências.` |
| `20` | `21` | `Contagens incoerentes.` |
| `abc` | — | `Informe números inteiros.` (o programa nem pergunta a segunda) |

<details>
<summary>👀 Tela completa com 20 e 15</summary>

```text
Demandas recebidas: 20
Demandas concluídas: 15
Pendências: 5
Concluído: 75.0 %
Até cinco pendências.
```

</details>

> ✏️ **Ao vivo:** mude o limite `5` para `10` (`elif pendencias <= 10:` e a mensagem correspondente) e teste `20` e `10` de novo. **Quem define o limite?** A gestão, não o programa.

---

## Complementar · Operacional — checklist de materiais

| Etapa | Conteúdo |
|---|---|
| **Problema** | Conferir, antes de uma atividade **previamente planejada** e fictícia, se documentos, rádio, materiais e combustível estão em ordem. |
| **Raciocínio humano** | "Está tudo conferido? E o combustível dá? Se faltar algo, o que exatamente?" |
| **Variáveis** | três `bool` + `combustivel_percentual` (`int`) |
| **Regras** | tudo ok e combustível ≥ 50% → completo; itens ok mas pouco combustível → abastecer; senão → listar o que falta |

```mermaid
flowchart TD
    A[Conferir itens] --> B{documentos and rádio<br/>and materiais?}
    B -->|Sim| C{combustível >= 50%?}
    C -->|Sim| D[Checklist completo.]
    C -->|Não| E[Pendência: abastecer]
    B -->|Não| F[Conferir os itens faltantes + lista]
```

<details open>
<summary>🐍 Código completo · <a href="operacional.py"><code>operacional.py</code></a></summary>

```python
# Módulo 06 — Operacional: checklist administrativo de materiais (complementar)
#     python3 06-aplicacoes-praticas/operacional.py
#
# Atividade previamente planejada e fictícia. O programa apenas confere itens;
# não autoriza saída nem qualquer ação operacional — isso cabe à chefia responsável.

# ===== DADOS FICTÍCIOS — altere aqui =====
documentos_conferidos = True
radio_conferido = False
materiais_conferidos = True
combustivel_percentual = 40
# =========================================

combustivel_suficiente = combustivel_percentual >= 50
itens_ok = documentos_conferidos and radio_conferido and materiais_conferidos

if itens_ok and combustivel_suficiente:
    print("Checklist completo.")
elif itens_ok:
    print("Itens conferidos. Pendência: abastecer o veículo.")
else:
    print("Conferir os itens faltantes.")
    if not documentos_conferidos:
        print("- documentos")
    if not radio_conferido:
        print("- rádio")
    if not materiais_conferidos:
        print("- materiais")
    if not combustivel_suficiente:
        print("- combustível abaixo de 50%")
```

</details>

```bash
python3 06-aplicacoes-praticas/operacional.py
```

<details>
<summary>👀 Resultado esperado</summary>

```text
Conferir os itens faltantes.
- rádio
- combustível abaixo de 50%
```

</details>

> ✏️ **Ao vivo:** `radio_conferido = True` → `Itens conferidos. Pendência: abastecer o veículo.` Depois `combustivel_percentual = 80` → `Checklist completo.` O programa **não autoriza** a saída; quem autoriza é a chefia.

---

## Complementar · Perícia Criminal — conferência documental

| Etapa | Conteúdo |
|---|---|
| **Problema** | Conferir se os campos de identificação, registro e acondicionamento de um material **fictício** foram informados no formulário. |
| **Raciocínio humano** | "Todos os campos do formulário estão informados? Se não, quais faltam?" |
| **Variáveis** | `numero_registro` (`str`) e três `bool` |
| **Regra** | os três informados → conferir conteúdo; senão → revisão documental, listando os campos |

```mermaid
flowchart LR
    A[Campos documentais] --> B{Todos informados?}
    B -->|Sim| C[Campos informados;<br/>conferir conteúdo]
    B -->|Não| D[Necessária conferência<br/>documental + lista]
```

<details open>
<summary>🐍 Código completo · <a href="pericia.py"><code>pericia.py</code></a></summary>

```python
# Módulo 06 — Perícia Criminal: conferência documental (complementar)
#     python3 06-aplicacoes-praticas/pericia.py
#
# Campos fictícios de identificação, registro e acondicionamento de um material.
# O programa confere se os campos foram INFORMADOS. Não examina o material,
# não atesta cadeia de custódia e não produz conclusão pericial.

# ===== DADOS FICTÍCIOS — altere aqui =====
numero_registro = "MAT-TREINO-0815"
identificacao_informada = True
registro_informado = True
acondicionamento_informado = False
# =========================================

print("Conferência documental —", numero_registro)

if identificacao_informada and registro_informado and acondicionamento_informado:
    print("Campos informados; conferir conteúdo.")
else:
    print("Necessária conferência documental.")
    if not identificacao_informada:
        print("- identificação")
    if not registro_informado:
        print("- registro")
    if not acondicionamento_informado:
        print("- acondicionamento")
```

</details>

```bash
python3 06-aplicacoes-praticas/pericia.py
```

<details>
<summary>👀 Resultado esperado</summary>

```text
Conferência documental — MAT-TREINO-0815
Necessária conferência documental.
- acondicionamento
```

</details>

> ✏️ **Ao vivo:** `acondicionamento_informado = True` → `Campos informados; conferir conteúdo.` Repare na palavra **conferir**: o programa não atesta cadeia de custódia nem examina o material.

---

## 🧭 Outras áreas, mesma lógica

Exemplos para discussão, **sem código**, todos fictícios:

| Área | Conferência que segue a mesma estrutura |
|---|---|
| **Investigação** | O relatório tem número, data, responsável e anexos listados? |
| **Medicina Legal** | Os campos administrativos da requisição (número, data, unidade solicitante) estão presentes? |
| **Papiloscopia** | A ficha de cadastro tem todos os campos obrigatórios preenchidos e legíveis? |
| **Tecnologia da Informação** | O chamado tem categoria, prioridade e descrição? O prazo de atendimento venceu? |
| **Análise de dados** | A linha da planilha tem data válida? O campo de quantidade é um número? |
| **Planejamento** | Quantas metas foram cumpridas? Qual o percentual? |

> 🗣️ **Pergunta para a turma:** qual conferência da **sua** rotina caberia em um `if`? Quais variáveis ela teria?

---

### ➡️ E agora?

Esses programas conferem **um** registro por vez, com regras escritas por nós. E quando são **milhares** de registros? E quando a regra não é tão óbvia? É aí que entram **dados em escala, Machine Learning e Inteligência Artificial**, e é aí que o seu MBA começa.

> 🕵️ **No laboratório virtual (Caso Rio Morto):** este conteúdo aparece no **Capítulo 09 · As 24 horas da delegacia**, com a história continuando de onde parou. [▶️ Abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/09_as_24_horas_da_delegacia.ipynb) · [📖 Ler o capítulo no GitHub](../colab/README.md#capítulo-09--as-24-horas-da-delegacia)

<div align="center">

[← 05 Lógica e condicionais](../05-logica-e-condicionais/README.md) · [🏠 Início](../README.md) · [🟦 Parte 1](../PARTE_1.md) · **[07 Dados e IA →](../07-conexao-com-dados-e-ia/README.md)**

</div>
