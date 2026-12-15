# 🧑‍🏫 Roteiro de mediação: Parte 2 (repetição e estruturas de dados)

[🏠 Início](../README.md) · [Roteiro da Parte 1](ROTEIRO_90_MINUTOS.md) · **Roteiro da Parte 2** · [Guia](GUIA_DE_MEDIACAO.md) · [Perguntas](PERGUNTAS_PARA_A_TURMA.md) · [Comandos](COMANDOS_AULA.md) · [Checklist](CHECKLIST_PRE_AULA.md)

> A Parte 2 cabe em **dois encontros de 90 minutos** (A e B), ou num encontro único usando a [rota reduzida](#-rota-reduzida-um-encontro-de-90-min).
> Mesmas regras da Parte 1: **duas janelas** (GitHub projetado e terminal na raiz), ciclo **Prever → Executar → Observar → Explicar → Modificar**, e cada alteração ao vivo é desfeita com `git restore <arquivo>`.
> **Novidade da Parte 2:** o **teste de mesa**. Peça que a turma tenha papel e caneta e trabalhe em duplas: uma pessoa lê o código, a outra anota as variáveis.

## ⏱️ Visão geral

| Encontro | Intervalo | Atividade | Página | Essencial? |
|---|---|---|---|---|
| A | 00–05 | Retomada: sequência e decisão | [05](../05-logica-e-condicionais/README.md) (fluxograma) | ✅ |
| A | 05–50 | Repetição: `while`, contador, acumulador, sentinela, `for` | [09](../09-repeticao/README.md) | ✅ núcleo |
| A | 50–88 | Listas: índice, `append`, percorrer, média/contagem/maior, lista de listas | [10](../10-listas/README.md) | ✅ (lista de listas pode encurtar) |
| A | 88–90 | Fechamento e exercícios P2-01 a P2-13 | [exercícios](../exercicios/PARTE_2.md) | ➖ |
| B | 00–20 | Tuplas: imutável, desempacotar, lista de tuplas | [11](../11-tuplas/README.md) | ✅ |
| B | 20–55 | Dicionários: chave/valor, `in`, `get`, percorrer, contar, somar por categoria | [12](../12-dicionarios/README.md) | ✅ |
| B | 55–85 | Do português estruturado ao Python; laboratório de erros | [13](../13-do-portugues-ao-python/README.md) | ✅ |
| B | 85–90 | Fechamento e exercícios P2-14 a P2-20 | [exercícios](../exercicios/PARTE_2.md) | ➖ |

---

## Encontro A

### 05–50 · Repetição

| | |
|---|---|
| **Objetivo** | Escrever repetições que **param**, usando as três partes da variável de controle |
| **Ilustrações** | `repeticao-conferencia.svg` → `anatomia-do-while.svg` → `contador-e-acumulador.svg` → `teste-de-mesa.svg` → `intervalo-range.svg` |
| **Conceito oral** | `if` executa no máximo uma vez; `while` volta e pergunta de novo. Início, condição, atualização. Contador soma 1; acumulador soma o valor. |
| **Perguntas** | "Com que valor o contador termina?" (6) · "Por que o `input` aparece duas vezes?" · "Quantas voltas tem `range(1, 10)`?" |
| **Terminal** | `02_enquanto.py` → `04_acumulador.py` → `05_repetir_ate_zero.py` (12, 8, 20, 0) → `07_para_intervalo.py` → `09_contar_pares.py` |
| **Alteração ao vivo** | Em `02_enquanto.py`: `<= 5` → `< 5`. Depois **apagar a atualização**, executar, mostrar a repetição sem fim e interromper com **`Ctrl+C`**. `git restore` |
| **Resultado esperado** | A turma faz o teste de mesa do acumulador e acerta `Soma de 1 a 5: 15` **antes** de executar |
| **Transição** | "Somamos os tempos, mas os valores sumiram. Como guardá-los?" |

💬 *"A repetição sem fim não estraga nada: é só um programa que esqueceu de chegar ao fim. `Ctrl+C` encerra."*
💬 *"O teste de mesa é o que o computador faz, só que no papel e devagar. Se o papel e a tela discordam, alguém se enganou, e quase sempre foi a nossa previsão."*

⏩ **Se atrasar:** pule `03_contagem_regressiva.py` e `10_nenhuma_vez.py` (cite-os oralmente) e mostre a tabuada só pela página.

### 50–88 · Listas

| | |
|---|---|
| **Objetivo** | Guardar, acessar e percorrer vários valores; reaplicar contador e acumulador numa lista |
| **Ilustrações** | `lista-escaninhos.svg` → `lista-de-listas-tabela.svg` |
| **Conceito oral** | Índice começa em 0; `-1` é o último; `append` acrescenta; `len` conta. `for valor in lista` percorre. |
| **Perguntas** | "O 4º dia está em qual índice?" · "Por que `maior` começa com `notas[0]` e não com 0?" · "`notas[1][2]` é de quem?" |
| **Terminal** | `01_criar_e_indice.py` → `02_adicionar_e_tamanho.py` → `04_media_contar_maior.py` → `05_lista_de_listas.py` |
| **Alteração ao vivo** | Acrescentar `print(unidades[10])` em `01_criar_e_indice.py` → ler `IndexError` → `git restore` |
| **Resultado esperado** | A turma preenche o teste de mesa do "maior" (tabela do módulo 10) |
| **Transição** | "Nome e nota ficaram em listas separadas. Como mantê-los juntos?" (abre o encontro B) |

⏩ **Se atrasar:** em lista de listas, mostre só `notas[1][2]` e a figura; deixe a repetição aninhada para o exercício P2-13.

---

## Encontro B

### 00–20 · Tuplas

| | |
|---|---|
| **Objetivo** | Diferenciar lista (muda) de tupla (registro fixo) e desempacotar |
| **Ilustração** | `lista-tupla-dicionario.svg` (só as duas primeiras colunas) |
| **Pergunta** | "`registro[0] = 'PR-9999'` funciona?" |
| **Terminal** | `01_tupla.py` → `03_lista_de_tuplas.py` |
| **Alteração ao vivo** | Incluir `("Participante E", 9.8)` em `03_lista_de_tuplas.py` e prever o novo resultado |
| **Transição** | "Para saber que a posição 1 é a data, é preciso decorar. E se cada valor tivesse um nome?" |

### 20–55 · Dicionários

| | |
|---|---|
| **Objetivo** | Acessar por chave; contar e somar por categoria |
| **Ilustrações** | `dicionario-fichario.svg` → `contar-com-dicionario.svg` → `lista-tupla-dicionario.svg` (completa) |
| **Conceito oral** | Mesma escrita altera ou inclui. `in` pergunta; `get` lê com padrão; chave inexistente gera `KeyError`. |
| **Perguntas** | "Como o Python sabe se é para alterar ou incluir?" · "O que acontece sem o `if tipo in contagem`?" |
| **Terminal** | `01_chave_e_valor.py` → `03_contar.py` (ler o passo a passo em voz alta) → `04_somar_por_categoria.py` |
| **Alteração ao vivo** | Acrescentar `("Gestão", 2)` em `04_somar_por_categoria.py`: a turma prevê `Gestão -> 14 h` |
| **Transição** | "Já temos todas as peças. Falta traduzir com segurança e entender quando algo dá errado." |

💬 *"Este 'agrupar e somar' é o que planilhas e ferramentas de dados fazem com um clique. Hoje vimos o que acontece por dentro."*

### 55–85 · Do português estruturado ao Python

| | |
|---|---|
| **Objetivo** | Traduzir linha a linha e ler mensagens de erro de baixo para cima |
| **Ilustrações** | `portugues-para-python.svg` → `anatomia-do-erro.svg` |
| **Perguntas** | "`input()` devolve qual tipo?" · "`Nota` e `nota` são a mesma variável?" · "Qual é a linha em Python?" (tabela do módulo 13) |
| **Terminal** | `01_media_duas_notas.py` (7.5 e 8; depois 7,5 com vírgula → `ValueError`) → `02_tipos_e_input.py` (21) → laboratório `erros/` |
| **Laboratório de erros** | Para cada arquivo de `erros/`: a turma **prevê o tipo do erro**, executa, lê a **última linha** e diz a correção. Faça pelo menos 01, 02, 04 e 07; os outros ficam como exercício. |
| **Alteração ao vivo** | Corrigir `erros/01_nameerror.py` no `nano`, executar, `git diff`, `git restore` |
| **Resultado esperado** | A turma lê a última linha **antes** de olhar o resto do traceback |

💬 *"Mensagem de erro não é bronca: é o Python dizendo onde olhar. Começamos sempre pela última linha."*

---

## ⏩ Rota reduzida (um encontro de 90 min)

| Intervalo | Página | Mostrar | Pular |
|---|---|---|---|
| 00–35 | [09](../09-repeticao/README.md) | `02_enquanto`, `04_acumulador` com teste de mesa, `05_repetir_ate_zero`, `07_para_intervalo` | regressiva, tabuada, nenhuma vez |
| 35–55 | [10](../10-listas/README.md) | `01_criar_e_indice`, `04_media_contar_maior` | `append` em laço, lista de listas |
| 55–60 | [11](../11-tuplas/README.md) | `03_lista_de_tuplas` | imutabilidade (só oral) |
| 60–75 | [12](../12-dicionarios/README.md) | `01_chave_e_valor`, `03_contar` | somar por categoria |
| 75–90 | [13](../13-do-portugues-ao-python/README.md) | tabela de tradução, `erros/01` e `erros/07` | maiúsculas, Colab |

## 🚨 Imprevistos típicos da Parte 2

| Situação | O que fazer |
|---|---|
| Programa "travado" esperando algo | Provavelmente é um `input()` esperando digitação. Digite o valor e `Enter`. |
| Repetição sem fim | `Ctrl+C`. Mostre que é o esperado quando falta a atualização. |
| `ValueError` ao digitar `7,5` | Ótimo gancho: decimal com **ponto**. Leia a última linha com a turma. |
| Traceback diferente do mostrado na página | O formato dos `^` e o caminho variam com a versão do Python; a **última linha** é a mesma. |
| Alguém editou um arquivo e não sabe desfazer | `git diff` para ver; `git restore <arquivo>` para desfazer. |
