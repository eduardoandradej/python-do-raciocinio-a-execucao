# ✅ Validação do laboratório virtual (Caso Lago Feio)

[🕵️ Caso Lago Feio](README.md) · [🏠 Início](../README.md)

Este documento separa o que **foi testado** do que **não foi**. Vale para os 12 capítulos (`colab/00_…` a `colab/11_…`), o notebook `gabarito_desafio_integrador.ipynb` e as páginas `colab/README.md` e `colab/GABARITO.md`.

## O que foi testado

| Verificação | Como | Resultado |
|---|---|---|
| Formato dos 13 notebooks | `nbformat.validate` (nbformat 5.11.1) | ✅ válidos |
| Execução completa em ambiente limpo | `colab/ferramentas/validar_notebooks.py`: cada notebook num kernel novo (Python 3.13, nbclient 0.11.0, matplotlib 3.11.2) | ✅ 13/13 |
| Erros de propósito | as células marcadas `raises-exception` (capítulos 01, 05 e 08) **falham** com o tipo indicado; nenhuma outra falha | ✅ |
| Previsões e construções | com `--respostas`, o validador escreve as respostas de [GABARITO.md](GABARITO.md) nos formulários 🔮 e as soluções nas células 🛠️, e exige feedback positivo | ✅ todas aceitas |
| Resposta errada | teste negativo: uma previsão errada é recusada | ✅ |
| Parâmetros editáveis | os 37 campos `#@param` levados ao máximo e ao mínimo (opções extremas, caixas invertidas, texto vazio ou livre), com execução completa | ✅ 0 falhas |
| Desafio integrador | as soluções do gabarito aplicadas no capítulo 10: a célula ✅ confere os 5 itens | ✅ 5/5 |
| Coerência dos dados | mesmos identificadores em todos os capítulos; no capítulo 10, os indicadores são **calculados** dos registros (7 documentos, 60 unidades, 3 pendências, 1110 mensagens, 3 de 4 laudos) | ✅ |
| Página do GitHub × notebooks | os blocos "Resultado" de [README.md](README.md) são produzidos executando as mesmas células dos notebooks (`gerar_paginas.py`) | ✅ idênticos |
| Blocos "📘 Aprenda sobre" | 45 blocos, um por código exibido; os mesmos textos na página e nos notebooks; tabelas conferidas (2 colunas) | ✅ |
| Blocos "💬 Código comentado" | 45 blocos, gerados por `comentar.py` a partir do próprio código; a árvore sintática (`ast`) de cada versão comentada é **idêntica** à do código original (45/45), ou seja, só mudam os comentários; nenhuma linha de instrução ficou sem comentário | ✅ |
| "🔁 Relembre da aula" e "🏢 Na sua realidade" | 12 blocos (um por capítulo), na página e nos notebooks; pontos conferidos com o conteúdo dos módulos correspondentes | ✅ |
| "🧭 Como usar esta trilha" e "🧭 O que é o quê" | na página e no capítulo 00; texto sem menção a tempo ou a instrutor | ✅ |
| Links e âncoras | verificador de links do repositório, incluindo os links dos módulos para os capítulos | ✅ |
| Mermaid | renderização em navegador sem interface | ✅ 0 erros |
| SVGs (3) | XML válido, `<title>`/`<desc>`, fundo próprio; conferidos visualmente | ✅ |
| Capítulo 11 (funções) | a sugestão de alteração ao vivo (`return` dentro do `for`) aplicada numa cópia: falha o `assert total_pendencias([]) == 0`, como o texto diz; o teste de parâmetros mínimos revelou uma divisão por zero em `percentual(total, parte)`, corrigida com o teste `total == 0` | ✅ |
| Visualizações | saídas HTML e gráficos dos capítulos 07 e 10 renderizados e conferidos | ✅ |
| Dados sensíveis | busca por credenciais, documentos pessoais, menções a instituições reais e a tempo de aula | ✅ nada encontrado |

## O que NÃO foi testado

- **Execução no Google Colab real**: não houve acesso a uma conta Colab. Formulários (`#@param`), `display-mode: "form"`, sumário lateral, `<details>` das pistas e dos blocos "Aprenda sobre" e "Código comentado" e o aspecto no tema escuro do Colab **não foram vistos no Colab**. A infraestrutura usa só `matplotlib` e `IPython`, que o Colab já traz.
- **Salvar uma cópia no Drive** não foi testado.
- Acessibilidade dos gráficos com leitores de tela não foi avaliada.
- Os comentários linha a linha são gerados por regras: foram lidos, mas a clareza para iniciantes não foi testada com participantes.

## Como repetir

```bash
python3 -m venv /tmp/nbenv && /tmp/nbenv/bin/pip install nbformat nbclient ipykernel matplotlib
```

```bash
/tmp/nbenv/bin/python colab/ferramentas/validar_notebooks.py python3 --respostas
```
