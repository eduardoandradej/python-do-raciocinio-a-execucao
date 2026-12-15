# 🧑‍🏫 Roteiro de mediação — 90 minutos

[🏠 Início](../README.md) · **Roteiro** · [Roteiro Parte 2](ROTEIRO_PARTE_2.md) · [Guia de mediação](GUIA_DE_MEDIACAO.md) · [Perguntas](PERGUNTAS_PARA_A_TURMA.md) · [Comandos](COMANDOS_AULA.md) · [Checklist](CHECKLIST_PRE_AULA.md)

> **Instrumento de mediação, não de leitura.** As falas sugeridas são pontos de partida: diga com as suas palavras.
> **Duas janelas abertas o tempo todo:** 🏫 navegador com o GitHub (projetado) e 🧪 terminal Ubuntu na **raiz** do repositório.
> **Ciclo em todo código:** Prever → Executar → Observar → Explicar → Modificar. Em cada `git diff`, desfaça depois com `git restore <arquivo>`.

## ⏱️ Visão geral

| Intervalo | Atividade | Página | Essencial? |
|---|---|---|---|
| 00–12 | Abertura e universo computacional | [00](../00-boas-vindas/README.md) → [01](../01-universo-computacional/README.md) | ✅ (01 pode encurtar) |
| 12–20 | GitHub, WSL, Ubuntu e Python | [02](../02-ambiente-de-execucao/README.md) | ✅ |
| 20–35 | Variáveis e tipos | [03](../03-variaveis-e-tipos/README.md) | ✅ |
| 35–45 | Operadores | [04](../04-operadores/README.md) | ✅ |
| 45–65 | Lógica e condicionais | [05](../05-logica-e-condicionais/README.md) | ✅ núcleo |
| 65–80 | Aplicações práticas | [06](../06-aplicacoes-praticas/README.md) | ✅ A e B; operacional e perícia são extras |
| 80–90 | Conexão com dados e IA | [07](../07-conexao-com-dados-e-ia/README.md) | ✅ |
| depois | Próximos passos e exercícios | [08](../08-proximos-passos/README.md) · [exercícios](../exercicios/README.md) | ➖ leitura |

---

## 00–12 · Abertura e universo computacional

| | |
|---|---|
| **Objetivo** | Gerar pertencimento ("vocês já pensam assim") e situar o Python no ecossistema |
| **Página** | [00-boas-vindas](../00-boas-vindas/README.md) (≈3 min) → [01-universo-computacional](../01-universo-computacional/README.md) (≈9 min) |
| **Ilustrações** | `pensamento-computacional-no-dia.svg` → `camadas-computador.svg` → `cliente-servidor.svg` → `vm-vs-conteiner.svg` → `nuvem-servicos.svg` → `raciocinio-para-codigo.svg` |
| **Conceito oral** | Pensar computacionalmente = organizar problema, informação e regra. Camadas: cada uma serve a de cima. Servidor é um papel. |
| **Pergunta** | "Quantas decisões vocês já tomaram hoje?" · "Quando você abre um sistema, onde ele está de fato?" |
| **Código / terminal** | nenhum, intencionalmente |
| **Alteração ao vivo** | — |
| **Resultado esperado** | A turma associa o cotidiano a condição, comparação e classificação |
| **Transição** | "Dentro de todo esse universo, onde entra o Python? No nosso caso, aqui, neste notebook." |

💬 *"Ninguém aqui precisa começar como programador. Vamos partir do raciocínio que vocês já usam no trabalho."*
💬 *"Notem a palavra 'papel': servidor é quem presta o serviço, não uma caixa especial."*

⏩ **Se atrasar:** no módulo 01, mostre só camadas, cliente-servidor e o mapa Mermaid. Abra VM, contêiner e nuvem por 30 segundos cada.

---

## 12–20 · GitHub, WSL, Ubuntu e Python

| | |
|---|---|
| **Objetivo** | Distinguir as ferramentas e executar o primeiro programa |
| **Página** | [02-ambiente-de-execucao](../02-ambiente-de-execucao/README.md) |
| **Ilustrações** | `sala-de-aula-e-laboratorio.svg`, `ambiente-da-aula.svg`, `git-vs-github.svg`, `anatomia-do-terminal.svg`, `ciclo-do-laboratorio.svg` |
| **Conceito oral** | Git ≠ GitHub. Terminal ≠ shell. Python é linguagem **e** interpretador. |
| **Pergunta** | "As aspas vão aparecer na tela?" |
| **Terminal** | `pwd` · `ls` · `python3 --version` · `git status` · `python3 02-ambiente-de-execucao/primeiro_programa.py` |
| **Alteração ao vivo** | `nano 02-ambiente-de-execucao/primeiro_programa.py` → trocar a 2ª mensagem por `"Python na Segurança Pública."` |
| **Resultado esperado** | Nova mensagem na tela; `git diff` mostra `-` e `+`; `git status` mostra `modified` |
| **Transição** | `git restore 02-ambiente-de-execucao/primeiro_programa.py` · "Mostramos textos. E quando a informação é uma quantidade?" |

💬 *"O GitHub é a nossa sala de aula. O terminal é o nosso laboratório."*
💬 *"O Git percebeu a mudança sozinho. Isso é versionamento: saber o que mudou, quando e por quê."*

---

## 20–35 · Variáveis e tipos

| | |
|---|---|
| **Objetivo** | Distinguir nome, valor e tipo; perceber que o tipo muda a operação |
| **Página** | [03-variaveis-e-tipos](../03-variaveis-e-tipos/README.md) |
| **Ilustrações** | `recipientes-e-tipos.svg` → `variaveis-na-memoria.svg` → `cartoes-de-variaveis.svg` → `numero-ou-texto.svg` |
| **Conceito oral** | Variável = etiqueta que referencia valor. Os 5 tipos. `=` atribui, `==` compara. Identificador é texto. |
| **Pergunta** | "`10 + 10` e `"10" + "10"` dão o mesmo resultado?" (votação de mãos) |
| **Terminal** | `python3 03-variaveis-e-tipos/01_variaveis.py` · `python3 03-variaveis-e-tipos/02_tipos.py` · *(se houver tempo)* `python3 03-variaveis-e-tipos/03_conversoes.py` |
| **Alteração ao vivo** | Em `01_variaveis.py`: `15` → `"15"`. Executar e mostrar o `TypeError` na última linha. Desfazer com `git restore`. |
| **Resultado esperado** | `20` e `1010`; o erro mostra que o tipo importa |
| **Transição** | "Com os dados representados, podemos calcular e comparar." |

💬 *"A analogia dos tonéis tem limite: a memória não tem tonéis. O que existe é uma etiqueta presa a um valor, e a etiqueta pode mudar de lugar."*
💬 *"Erro não é fracasso: é o Python explicando o que não entendeu. Vamos ler a última linha da mensagem juntos."*

---

## 35–45 · Operadores

| | |
|---|---|
| **Objetivo** | Calcular e comparar; ligar comparação a `True`/`False` |
| **Página** | [04-operadores](../04-operadores/README.md) |
| **Ilustração** | `operadores.svg` |
| **Conceito oral** | `/` gera float. Comparação = pergunta de sim ou não. |
| **Pergunta** | "Com 12 pendências, `pendentes > 10` dá o quê?" |
| **Terminal** | `python3 04-operadores/01_aritmeticos.py` · `python3 04-operadores/02_comparacoes.py` |
| **Alteração ao vivo** | `nano 04-operadores/02_comparacoes.py`: `processados = 30` → executar → `git diff` → `git restore` |
| **Resultado esperado** | `Pendências: 0` e as respostas `False/True/False/True` |
| **Transição** | "Um `True` sozinho não faz nada. O que o programa deve fazer com ele?" |

---

## 45–65 · Lógica e condicionais ⭐

| | |
|---|---|
| **Objetivo** | Prever o caminho de `if`/`elif`/`else`; combinar condições |
| **Página** | [05-logica-e-condicionais](../05-logica-e-condicionais/README.md) |
| **Ilustrações** | fluxograma Mermaid de sair de casa → `anatomia-do-if.svg` → `09-decisoes.svg` → `and-or-not.svg` |
| **Conceito oral** | Dois-pontos e recuo delimitam blocos. Só o primeiro bloco verdadeiro executa. A ordem das perguntas importa. |
| **Perguntas** | "O que vocês acham que acontecerá quando eu executar?" · "E se tiver guarda-chuva?" · "Por que testar o zero primeiro?" |
| **Terminal** | `python3 05-logica-e-condicionais/01_saindo_de_casa.py` · `python3 05-logica-e-condicionais/02_operadores_logicos.py` · `python3 05-logica-e-condicionais/03_condicionais.py` |
| **Alterações ao vivo** | `01`: `guarda_chuva = True`, depois `chovendo = False` · `02`: `chaves = False` · `03`: `pendencias` = 0, 5, 6 |
| **Resultado esperado** | `Buscar alternativa` → `Levar guarda-chuva` → `Sair normalmente` · `Nenhuma` / `Até cinco` / `Mais de cinco` |
| **Transição** | "Temos dados, cálculos e decisões. Vamos montar programas da rotina." |

💬 *"O computador só conhece as condições que conseguimos representar. O que não está escrito, ele não considera."*
💬 *"Reparem: o programa diz 'necessária conferência humana'. Ele organiza; quem decide é o profissional."*

⏩ **Se atrasar:** pule a tabela-verdade completa (mostre só `and`) e faça só `pendencias = 0` e `6`.

---

## 65–80 · Aplicações práticas

| | |
|---|---|
| **Objetivo** | Aplicar tudo em problemas profissionais fictícios; introduzir `input()` |
| **Página** | [06-aplicacoes-praticas](../06-aplicacoes-praticas/README.md) |
| **Ilustrações** | `11-contextos.svg`, fluxogramas Mermaid, `entrada-processamento-saida.svg` |
| **Conceito oral** | Problema → raciocínio → variáveis → regras → fluxograma → código. Presença ≠ veracidade. `input()` sempre devolve texto. |
| **Perguntas** | "O registro está completo?" · "Com 20 recebidas e 21 concluídas, o que deveria acontecer?" |
| **Terminal (A)** | `python3 06-aplicacoes-praticas/inteligencia.py` → editar `fonte = "Registro de treinamento"` → executar |
| **Terminal (B)** | `python3 06-aplicacoes-praticas/gestao.py`, com as entradas `20`/`15`, depois `20`/`21`, depois `abc` |
| **Resultado esperado** | A: `Solicitar complementação…` / `- falta: fonte` → `Campos preenchidos; revisar conteúdo.` · B: `Pendências: 5`, `Concluído: 75.0 %`, `Até cinco pendências.` → `Contagens incoerentes.` → `Informe números inteiros.` |
| **Extras** | `operacional.py` e `pericia.py`, só se sobrar tempo ou como leitura |
| **Transição** | "E com dez mil registros? E quando a regra não é óbvia?" |

💬 *"Um campo preenchido não prova que a informação é correta. Avaliar a fonte continua sendo trabalho do analista."*

---

## 80–90 · Conexão com dados e IA

| | |
|---|---|
| **Objetivo** | Situar os fundamentos no MBA; diferenciar regra, ML e IA generativa |
| **Página** | [07-conexao-com-dados-e-ia](../07-conexao-com-dados-e-ia/README.md) |
| **Ilustrações** | `jornada-dos-dados.svg`, `da-regra-a-ia.svg` |
| **Conceito oral** | `if` não é IA. ML aprende padrões a partir de dados. IA generativa produz conteúdo. Todos exigem validação humana. |
| **Pergunta final** | "Antes de pedir a uma IA que resolva um problema, conseguimos descrever o problema, os dados necessários e o que seria uma resposta correta?" |
| **Terminal** | nenhum |
| **Fechamento** | Retome a tarefa que cada um imaginou no módulo 00 e mostre a trilha do [módulo 08](../08-proximos-passos/README.md) |

💬 *"Programar é transformar raciocínio em instruções que um computador consegue executar. O raciocínio continua sendo de vocês."*

---

## 🚨 Rota reduzida (atraso de 15 minutos ou mais)

| Preserve (essencial) | Corte ou transforme em leitura |
|---|---|
| Provocação inicial (1 min) | Hardware, sistemas operacionais e nuvem em detalhe |
| Camadas + cliente-servidor (4 min) | VM × contêiner (cite em uma frase) |
| `primeiro_programa.py` + `git diff` (5 min) | `03_conversoes.py` e `01_aritmeticos.py` |
| `10 + 10` × `"10" + "10"` e `=` × `==` (8 min) | Tabela-verdade completa |
| `02_comparacoes.py` (5 min) | Operacional e perícia |
| Chuva com três caminhos + `pendencias` 0/5/6 (15 min) | Alterações extras ao vivo |
| Gestão com `input()` (8 min) | Inteligência (vira exercício) |
| "`if` não é IA" + pergunta final (5 min) | Mermaid de ML |

**Total da rota reduzida: cerca de 51 minutos de conteúdo essencial**, com folga para perguntas.
