<div align="center">

[🏠 Início](../README.md) · [🟦 Parte 1](../PARTE_1.md) · [← 07 Dados e IA](../07-conexao-com-dados-e-ia/README.md) · **08 Próximos passos** · [Parte 2: 09 Repetição →](../09-repeticao/README.md) · [🕵️ Colab: cap. 10](../colab/README.md#capítulo-10--do-dado-ao-conhecimento)

`📚 para continuar estudando`

</div>

# 08 · Próximos passos

> **Objetivo:** mostrar como cada novo conteúdo se conecta ao anterior. Este módulo **não é ministrado** durante a aula.

![Trilha de aprendizagem, de variáveis até Inteligência Artificial](../assets/diagramas/trilha-de-aprendizagem.svg)

```mermaid
flowchart LR
    H["⭐ Hoje<br/>variáveis · tipos<br/>operadores · if"] --> L[Listas]
    H --> DI[Dicionários]
    L --> R["Repetição<br/>for / while"]
    DI --> R
    R --> F[Funções]
    F --> AR[Arquivos]
    AR --> CJ[CSV e JSON]
    CJ --> BD[Bancos de dados]
    CJ --> API[APIs]
    BD --> PD[Pandas]
    API --> PD
    PD --> VZ[Visualização]
    PD --> ML[Machine Learning]
    ML --> IA[Inteligência Artificial]
```

| Próximo passo | Para que serve | Como se apoia no que você já sabe |
|---|---|---|
| **Listas** → [módulo 10](../10-listas/README.md) | guardar vários valores em ordem | uma lista é uma variável que referencia **vários** valores |
| **Dicionários** → [módulo 12](../12-dicionarios/README.md) | representar um registro com campos (`"fonte": "..."`) | é o `inteligencia.py` com os campos agrupados |
| **Repetição** (`for`, `while`) → [módulo 09](../09-repeticao/README.md) | aplicar a mesma regra a muitos registros | o `if` de hoje, executado mil vezes |
| **Funções** | dar nome a uma lógica e reutilizá-la | "conferir registro" vira um comando seu |
| **Arquivos** | ler e gravar dados | o `input()` de hoje, vindo de um arquivo |
| **CSV e JSON** | formatos de troca de dados | tudo chega como **texto** → conversões |
| **Bancos de dados** | consultar informações estruturadas | o servidor do módulo 01, agora por dentro |
| **APIs** | sistemas conversando entre si | cliente-servidor, com dados em vez de páginas |
| **Pandas** | tabelas inteiras em poucas linhas | operadores e condições aplicados a colunas |
| **Visualização** | comunicar resultados com gráficos | a "saída" do programa, em forma visual |
| **Machine Learning** | aprender padrões a partir de dados | dados bem tipados e validados são o ponto de partida |
| **Inteligência Artificial** | modelos treinados, usados por código | entender o problema antes de automatizar |

<details>
<summary>📌 <b>Resumo em uma tela</b></summary>

![O que vem depois?](../assets/diagramas/13-trilha.svg)

</details>

## 🏋️ Pratique antes de avançar

- [Exercícios de fixação](../exercicios/README.md), com [gabaritos](../exercicios/gabaritos/README.md)
- Referência complementar: [Tutorial oficial de Python, em português](https://docs.python.org/pt-br/3/tutorial/)

---

> 🕵️ **No laboratório virtual (Caso Rio Morto):** este conteúdo aparece no **Capítulo 10 · Do dado ao conhecimento**, com a história continuando de onde parou. [▶️ Abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/10_do_dado_ao_conhecimento.ipynb) · [📖 Ler o capítulo no GitHub](../colab/README.md#capítulo-10--do-dado-ao-conhecimento)

<div align="center">

[← 07 Dados e IA](../07-conexao-com-dados-e-ia/README.md) · [🏠 Início](../README.md) · [🟦 Parte 1](../PARTE_1.md) · [🏋️ Exercícios](../exercicios/README.md) · **[Parte 2: 09 Repetição →](../09-repeticao/README.md)**

</div>
