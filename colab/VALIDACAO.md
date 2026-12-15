# ✅ Validação do laboratório virtual (Colab)

[🧪 Laboratório virtual](README.md) · [🏠 Início](../README.md)

Este documento separa o que **foi testado** do que **não foi**. Vale para `colab/` (notebooks 00–10), `colab/caso-rio-morto/` e `colab/pratica-integrada/`.

## O que foi testado

| Verificação | Como | Resultado |
|---|---|---|
| Formato dos 25 notebooks | `nbformat.validate` (nbformat 5.11.1) | ✅ válidos |
| Execução completa em ambiente limpo | `colab/ferramentas/validar_notebooks.py`: cada notebook num kernel novo (Python 3.13, nbclient 0.11.0, matplotlib 3.11.2) | ✅ 25/25; 306 células de código |
| Erros de propósito | as 8 células marcadas `raises-exception` **falham** com o tipo indicado; nenhuma outra célula falha | ✅ |
| Previsões e construções | com `--respostas`, o validador escreve as respostas de [GABARITOS.md](GABARITOS.md) nos 36 formulários de previsão e as soluções nas 28 células de construção, e exige o feedback ✅ | ✅ 64/64 aceitas |
| Feedback de resposta errada | teste negativo: uma previsão errada foi recusada | ✅ |
| Parâmetros editáveis | os 63 campos `#@param` levados ao **máximo** (última opção, sliders no máximo, caixas invertidas, texto livre) e ao **mínimo** (primeira opção, sliders no mínimo, texto vazio), com execução completa | ✅ 0 falhas nos dois casos |
| Independência de arquivos locais | os notebooks trazem os dados nas células e não abrem arquivos, URLs nem serviços externos | ✅ |
| Saídas das páginas | os blocos "Resultado" de [pratica-integrada/README.md](pratica-integrada/README.md) são gerados executando o próprio código (`gerar_paginas.py`) | ✅ idênticos à execução |
| Links e imagens das páginas | verificador de links relativos e âncoras do repositório | ✅ |
| Diagramas Mermaid | renderização com Mermaid em navegador sem interface | ✅ 0 erros |
| SVGs novos (3) | XML válido, `<title>`/`<desc>`, fundo próprio; conferidos visualmente | ✅ |
| Visualizações dos notebooks | saídas HTML e gráficos renderizados em navegador sem interface e conferidos por amostragem | ✅ |
| Dados sensíveis | busca por credenciais, documentos pessoais, menções a instituições reais e a tempo de aula | ✅ nada encontrado |
| Arquivos preexistentes | nenhum arquivo fora de `colab/` foi alterado | ✅ |

Os notebooks são publicados **sem saídas**; o conteúdo é gerado por `colab/ferramentas/gerar_notebooks.py` e as páginas por `colab/ferramentas/gerar_paginas.py`.

## O que NÃO foi testado

- **Execução no Google Colab real.** Não houve acesso a uma conta Colab neste ambiente. A renderização dos formulários (`#@param`), o modo `display-mode: "form"`, o sumário lateral, os `<details>` em Markdown e o aspecto das saídas HTML no tema escuro do Colab **não foram vistos no Colab**. O Colab já traz `matplotlib` e `IPython`, as únicas bibliotecas usadas pela infraestrutura.
- Os botões **Open in Colab** só funcionam depois que os arquivos estão publicados no branch `main` do GitHub.
- O comportamento de **Salvar uma cópia no Drive** não foi testado.
- Leitores de tela e acessibilidade dos gráficos não foram avaliados.

## Como repetir

```bash
python3 -m venv /tmp/nbenv && /tmp/nbenv/bin/pip install nbformat nbclient ipykernel matplotlib
```

```bash
/tmp/nbenv/bin/python colab/ferramentas/validar_notebooks.py python3 --respostas
```
