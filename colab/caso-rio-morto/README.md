<div align="center">

# 🕵️ Caso Rio Morto

**Um estudo de caso fictício para aprender Python do registro ao conhecimento**

[🏠 Início](../../README.md) · [🧪 Laboratório virtual](../README.md) · [🧩 Prática integrada](../pratica-integrada/README.md) · [🔑 Gabarito](GABARITO.md)

[![Abrir o índice no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/indice.ipynb)

</div>

> ⚖️ **Caso inteiramente fictício.** Rio Morto, o Vereador X, as pessoas, as unidades, os números de procedimento e todos os dados foram **inventados** para fins educacionais. Qualquer semelhança com fatos reais é coincidência. Material **complementar, independente e não oficial**.
> Os programas **organizam, conferem, contam e comparam** registros. Eles **não** indicam autoria, suspeição ou culpabilidade e **não** substituem análise pericial, investigativa ou jurídica.

## 🎬 A história

Na noite de 14/03/2026, o **Vereador X**, do município fictício de **Rio Morto**, foi encontrado sem vida às margens da Estrada Fictícia da Serra Velha. A partir daí, plantão, cartório, investigação, inteligência, operações e polícia técnico-científica produzem **registros**.

Em 11 capítulos você vai **organizar** esses registros com Python. O objetivo **não** é resolver o caso: é mostrar como dados bem organizados apoiam o trabalho profissional, e onde termina o que o programa pode dizer.


| Elemento | Dado fictício |
|---|---|
| Município | **Rio Morto** (fictício) |
| Fato | o **Vereador X** foi encontrado sem vida na **Estrada Fictícia da Serra Velha, km 12** |
| Data e hora da comunicação | 14/03/2026, por volta de 23:40 |
| Unidade | **Delegacia Fictícia de Rio Morto (DFRM)** |
| Registro de ocorrência | **RO-0147/2026-DFRM** |
| Inquérito policial | **IP-0062/2026-DFRM** |
| Setores | Plantão · Cartório · Seção de Investigação (SI) · Núcleo de Inteligência (NI) · Criminalística (CRIM) · Medicina Legal (ML) · Papiloscopia (PAP) · Operações (OP) · Gestão (GES) |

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
| [00](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap00_a_historia_comeca.ipynb) | **A história começa** | Noite de 14/03/2026: o plantão registra a comunicação. Os primeiros dados viram variáveis com o tipo certo. | Variáveis e tipos | Delegacia e plantão | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap00_a_historia_comeca.ipynb) |
| [01](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap01_a_ocorrencia.ipynb) | **A ocorrência** | Campos mínimos e requisições à Perícia e à Medicina Legal: `if/else`, `and`, `or`, `not` apontam pendências administrativas. | Condicionais | Delegacia e plantão | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap01_a_ocorrencia.ipynb) |
| [02](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap02_as_primeiras_constatacoes.ipynb) | **As primeiras constatações** | A Criminalística relaciona os vestígios VST-01 a VST-06 numa lista: índices, `len`, `append`. | Listas | Polícia técnico-científica | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap02_as_primeiras_constatacoes.ipynb) |
| [03](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap03_os_registros_da_investigacao.ipynb) | **Os registros da investigação** | Termos de declaração DEP-01 a DEP-04 como tuplas: registros formais que não se alteram. | Tuplas | Investigação | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap03_os_registros_da_investigacao.ipynb) |
| [04](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap04_processando_informacoes.ipynb) | **Processando informações** | Diligências DIL-01 a DIL-06: contador de cumpridas e acumulador de horas, com teste de mesa. | Repetição: contador e acumulador | Análise de dados e gestão | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap04_processando_informacoes.ipynb) |
| [05](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap05_a_dimensao_temporal.ipynb) | **A dimensão temporal** | A agenda **pública** fictícia do dia (Pontos A–D) percorrida em ordem com `for horario, local in registros`. | Lista de tuplas em ordem | Investigação | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap05_a_dimensao_temporal.ipynb) |
| [06](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap06_a_inteligencia_policial.ipynb) | **A inteligência policial** | Documentos DOC-01 a DOC-08 contados por origem e por tipo com dicionários. | Dicionários: contar e agrupar | Inteligência | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap06_a_inteligencia_policial.ipynb) |
| [07](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap07_os_desdobramentos.ipynb) | **Os desdobramentos da investigação** | Operação Serra Velha: materiais M-01 a M-05 com lacres, como lista de dicionários; filtros e totais por equipe. | Lista de dicionários: filtros | Operações | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap07_os_desdobramentos.ipynb) |
| [08](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap08_os_dados_digitais.ipynb) | **Os dados digitais** | Tabela sintética do laudo do aparelho DSP-01: contar por contato e ordenar no tempo, sem extrair nada. | Filtrar, contar e ordenar registros | Polícia técnico-científica | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap08_os_dados_digitais.ipynb) |
| [09](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap09_conectando_as_informacoes.ipynb) | **Conectando as informações** | Auto de apreensão × depósito: o que confere, o que diverge, o que falta. Coincidências viram pontos para revisão humana. | Comparar estruturas: comuns, divergentes, ausentes | Inteligência | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap09_conectando_as_informacoes.ipynb) |
| [10](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap10_do_dado_ao_conhecimento.ipynb) | **Do dado ao conhecimento** | Indicadores, painel e relatório de situação do IP-0062/2026-DFRM. | Indicadores, painel e relatório | Análise de dados e gestão | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap10_do_dado_ao_conhecimento.ipynb) |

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
