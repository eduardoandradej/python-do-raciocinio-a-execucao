<div align="center">

[🏠 Início](../README.md) · [🟦 Parte 1](../PARTE_1.md) · [← 06 Aplicações práticas](../06-aplicacoes-praticas/README.md) · **07 Dados e IA** · [08 Próximos passos →](../08-proximos-passos/README.md) · [🕵️ Colab: cap. 10](../colab/README.md#capítulo-10--do-dado-ao-conhecimento)

`🟨🟨🟨🟨🟨🟨🟨🟨 módulo 07 de 08`

</div>

# 07 · Conexão com Big Data e Inteligência Artificial

> **Objetivo:** mostrar onde os fundamentos de hoje aparecem no MBA, e onde **não** há IA.

## 🧭 A jornada dos dados

**Dados → Organização → Processamento → Análise → Informação → Apoio à decisão**

![Seis etapas, dos dados ao apoio à decisão, com o papel do Python em cada uma](../assets/diagramas/jornada-dos-dados.svg)

| O que Python faz no mundo real | Relação com a aula de hoje |
|---|---|
| Ler arquivos e planilhas | os dados chegam como **texto** → conversões (módulo 03) |
| Tratar e validar registros | `if`, `and`, `not`, campos vazios (módulos 05 e 06) |
| Integrar sistemas | entrada → processamento → saída (módulo 06) |
| Automatizar tarefas repetitivas | as mesmas regras, aplicadas a milhares de linhas |
| Análise estatística | operadores, médias, percentuais (módulo 04) |
| Visualização de dados | gráficos a partir dos valores calculados |
| Machine Learning | modelos que aprendem padrões a partir de dados |
| Inteligência Artificial | modelos treinados, usados por meio de código |

<details>
<summary>📌 <b>Resumo em uma tela</b></summary>

![Do dado ao apoio à decisão](../assets/diagramas/12-dados-ia.svg)

</details>

---

## 🤖 `if` não é Inteligência Artificial

![Programação tradicional, automação por regras, Machine Learning e IA generativa](../assets/diagramas/da-regra-a-ia.svg)

| Abordagem | Quem define a regra? | Exemplo didático (fictício) |
|---|---|---|
| **Programação tradicional** | a pessoa, instrução por instrução | calcular pendências (`recebidos - concluidos`) |
| **Automação baseada em regras** | a pessoa, com regras fixas em grande volume | sinalizar campo vazio em 10 mil registros |
| **Machine Learning** | o modelo aprende padrões a partir de exemplos | estimar a demanda agregada de um setor pelo histórico, com validação |
| **IA generativa** | um modelo pré-treinado gera conteúdo novo | rascunhar a síntese de um documento fictício, **com revisão humana** |

> 💡 Os programas do módulo 06 são **automação por regras**: úteis, transparentes e auditáveis, mas sem "inteligência". Machine Learning e IA generativa **não dispensam** dados de qualidade, validação, segurança, governança e julgamento humano.

```mermaid
flowchart LR
    subgraph T["Programação tradicional"]
        direction LR
        R1[Regras escritas<br/>por pessoas] --> P1[Programa]
        D1[Dados] --> P1
        P1 --> S1[Respostas]
    end
    subgraph M["Machine Learning"]
        direction LR
        D2[Dados] --> P2[Treinamento]
        S2[Respostas conhecidas<br/>do passado] --> P2
        P2 --> R2[Modelo:<br/>regras aprendidas]
    end
```

---

## 🗣️ Pergunta final

> **Antes de pedir a uma IA que resolva um problema, conseguimos descrever o problema, as informações necessárias e o que seria uma resposta correta?**

Volte à tarefa que você imaginou no [módulo 00](../00-boas-vindas/README.md). Agora você consegue dizer:

- quais **variáveis** ela teria, e de que **tipo**?
- quais **comparações** e **condições** ela exigiria?
- o que é **regra** e o que exige **avaliação humana**?

---

## 🎯 O que você aprendeu hoje

| ✅ | Você consegue... |
|---|---|
| 🧭 | situar Python entre hardware, sistemas operacionais, redes, VMs, contêineres e nuvem |
| 🧪 | executar um programa no terminal e ver a alteração com `git diff` |
| 🛢️ | representar informações com `int`, `float`, `str`, `bool` e `None` |
| ⚖️ | calcular e comparar com operadores |
| 🚦 | descrever decisões com `if`, `elif`, `else`, `and`, `or` e `not` |
| 🗂️ | transformar uma conferência da rotina em um programa curto |

> ### Programar é transformar raciocínio em instruções que um computador consegue executar.

---

### ➡️ E agora?

Tudo o que vem a seguir no MBA (planilhas, bancos de dados, APIs, pandas, modelos) **se apoia** nesta base. A trilha abaixo mostra o caminho, um passo de cada vez.

> 🕵️ **No laboratório virtual (Caso Rio Morto):** este conteúdo aparece no **Capítulo 10 · Do dado ao conhecimento**, com a história continuando de onde parou. [▶️ Abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/10_do_dado_ao_conhecimento.ipynb) · [📖 Ler o capítulo no GitHub](../colab/README.md#capítulo-10--do-dado-ao-conhecimento)

<div align="center">

[← 06 Aplicações práticas](../06-aplicacoes-praticas/README.md) · [🏠 Início](../README.md) · [🟦 Parte 1](../PARTE_1.md) · **[08 Próximos passos →](../08-proximos-passos/README.md)**

</div>
