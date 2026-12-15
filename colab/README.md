<div align="center">

# 🧪 Laboratório virtual no Google Colab

**Python: Do Raciocínio à Execução** · executar, experimentar e construir direto no navegador

[🏠 Início](../README.md) · [🟦 Parte 1](../PARTE_1.md) · [🟩 Parte 2](../PARTE_2.md) · [🕵️ Caso Rio Morto](caso-rio-morto/README.md) · [🧩 Prática integrada](pratica-integrada/README.md)

</div>

> ⚖️ **Material complementar, independente e não oficial**, sem vínculo com o ambiente acadêmico da FGV ou com qualquer instituição. Todos os dados são **fictícios**. Os programas organizam, conferem, contam e calculam; **não** decidem abordagem, suspeição, culpabilidade, uso da força, diagnóstico ou conclusão pericial. Veja o [aviso de independência](../DISCLAIMER.md).

## 🏫 Três ambientes, um mesmo aprendizado

![GitHub para compreender o conceito, Colab para observar o comportamento, Ubuntu para escrever; três níveis de autonomia](assets/tres-ambientes.svg)

| Ambiente | Papel | Para quem |
|---|---|---|
| **GitHub** | sala de aula: explicação, ilustrações, resultado esperado | todos |
| **Google Colab** | laboratório virtual: executar e mudar valores **sem instalar nada** | quem tem dificuldade com o terminal começa por aqui |
| **Ubuntu (WSL)** | laboratório de escrita: criar e executar programas | quem já está confortável com o terminal |

Em todo notebook há três **níveis de autonomia**:

| 👀 Acompanhar | 🧪 Experimentar | 🛠️ Construir |
|---|---|---|
| ler, **prever** e executar o código pronto | mudar valores nos **formulários** e observar | completar uma célula e **verificar** automaticamente |

## ▶️ Como usar

1. Clique em um botão **Open in Colab** abaixo. É preciso entrar com uma conta Google.
2. Faça **Arquivo → Salvar uma cópia no Drive**. Você trabalha na **sua** cópia, e o original do repositório não muda.
3. Execute primeiro a célula **🔧 Infraestrutura didática**. Ela só desenha cartões, tabelas, linhas do tempo e gráficos e **não é conteúdo da aula**.
4. Execute as demais células **em ordem**, com ▶️ ou `Ctrl+Enter`. O sumário fica no ícone ☰ à esquerda.
5. Em cada código: **Prever → Executar → Observar → Explicar → Modificar**. Escreva a previsão no formulário 🔮 e confira.
6. Campos à direita das células (texto, número, lista, controle deslizante, caixa de seleção) são **formulários**: mude o valor e execute de novo. No terminal, isso seria `input()`.

> 💡 Se o Colab desconectar, as variáveis se perdem: use **Ambiente de execução → Executar anteriores**. Os notebooks não precisam de instalação, arquivos locais ou serviços externos.

## 📚 Notebooks

| # | Notebook | Assuntos | No GitHub | Abrir |
|---|---|---|---|---|
| 00 | Boas-vindas ao laboratório | três ambientes, formulários, ciclo de aprendizagem | [00](../00-boas-vindas/README.md) · [02](../02-ambiente-de-execucao/README.md) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/00_boas_vindas.ipynb) |
| 01 | Variáveis e operadores | tipos, conversão, aritméticos, relacionais, lógicos | [03](../03-variaveis-e-tipos/README.md) · [04](../04-operadores/README.md) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/01_variaveis_e_operadores.ipynb) |
| 02 | Condicionais | `if/elif/else`, `and/or/not`, diagramas de decisão | [05](../05-logica-e-condicionais/README.md) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/02_condicionais.ipynb) |
| 03 | Repetição | `while`, `for`, `range`, contador, acumulador, teste de mesa | [09](../09-repeticao/README.md) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/03_repeticao.ipynb) |
| 04 | Listas | índices, `append`, alterar, remover, `in`, percurso | [10](../10-listas/README.md) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/04_listas.ipynb) |
| 05 | Tuplas | registros fixos, desempacotamento, lista × tupla | [11](../11-tuplas/README.md) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/05_tuplas.ipynb) |
| 06 | Dicionários | chave → valor, `get`, `keys/values/items`, contar e agrupar | [12](../12-dicionarios/README.md) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/06_dicionarios.ipynb) |
| 07 | Estruturas combinadas | a mesma tabela como lista de listas, de tuplas e de dicionários | [10](../10-listas/README.md) · [11](../11-tuplas/README.md) · [12](../12-dicionarios/README.md) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/07_estruturas_combinadas.ipynb) |
| 08 | Do português ao Python | a troca de palavras, mensagens de erro | [13](../13-do-portugues-ao-python/README.md) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/08_portugues_para_python.ipynb) |
| 09 | Aplicações policiais | plantão, equipes, logística, Criminalística, Medicina Legal, Papiloscopia, bens, mandados | [06](../06-aplicacoes-praticas/README.md) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/09_aplicacoes_policiais.ipynb) |
| 10 | 24 horas de atividade policial: dos registros à informação | dinâmica integradora em grupos, painel final | [07](../07-conexao-com-dados-e-ia/README.md) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/10_dinamica_integradora.ipynb) |

## 🕵️ Estudo de caso e atividade integrada

| Material | O que é | Abrir |
|---|---|---|
| [**Caso Rio Morto**](caso-rio-morto/README.md) | estudo de caso narrativo em 11 capítulos independentes: a morte fictícia de um vereador do município fictício de Rio Morto, contada pelos registros das equipes | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/indice.ipynb) |
| [**Prática integrada**](pratica-integrada/README.md) | atividade única em 10 etapas, do registro inicial ao desafio integrador, com gabarito comentado | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/pratica-integrada/pratica_integrada.ipynb) |

## 🧱 Como cada notebook é organizado

- **Capa** e **sumário** navegável (ícone ☰).
- **Célula 🔧 de infraestrutura didática**, separada e identificada: desenha as visualizações e dá o feedback. Você **não** precisa entendê-la.
- **Atividades** com: contexto profissional → problema → representação visual → raciocínio → algoritmo em português estruturado → código → 🔮 previsão → execução → resultado → 🧪 experimentação → explicação → 🛠️ desafio.
- Toda visualização tem uma **saída em texto** equivalente, produzida pelo próprio código da aula com `print`.
- **Gabaritos** em arquivos separados: [GABARITOS.md](GABARITOS.md) e [caso-rio-morto/GABARITO.md](caso-rio-morto/GABARITO.md).

O conteúdo usa apenas o que foi visto no curso: variáveis, tipos, operadores, condicionais, `for`, `while`, listas, tuplas e dicionários. **Não** usa funções definidas pelo participante, classes, Pandas, NumPy, bancos de dados, APIs ou modelos de IA. Gráficos e tabelas formatadas ficam só na célula de infraestrutura.

## 🔗 Ponte com o MBA

Contar, somar, filtrar, agrupar e conferir registros são as operações por trás de **Analytics**, **Business Intelligence**, **Engenharia de Dados** e **Inteligência Artificial**. Aqui elas aparecem em pequena escala e com código explícito. A interpretação e a decisão continuam **humanas**.

## 🛠️ Para quem mantém o material

Os notebooks são **gerados** por `colab/ferramentas/` (não edite os `.ipynb` à mão):

```bash
python3 colab/ferramentas/gerar_notebooks.py
```

```bash
python3 colab/ferramentas/gerar_paginas.py
```

A validação (que exige `nbclient`, `ipykernel` e `matplotlib`) executa cada notebook num kernel limpo; com `--respostas`, ela preenche o gabarito e exige feedback positivo. Detalhes em [VALIDACAO.md](VALIDACAO.md).

---

<div align="center">

[🏠 Início](../README.md) · [🕵️ Caso Rio Morto](caso-rio-morto/README.md) · [🧩 Prática integrada](pratica-integrada/README.md) · [🔑 Gabaritos](GABARITOS.md)

</div>
