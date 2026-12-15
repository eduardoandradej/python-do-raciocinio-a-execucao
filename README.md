<div align="center">

![Python — Do Raciocínio à Execução](assets/banners/banner-principal.svg)

### Uma introdução ao pensamento computacional aplicada à Segurança Pública, Dados e Inteligência Artificial

`⏱️ Parte 1 · 90 min`  `🔁 Parte 2 · repetição e estruturas de dados` · `🐍 Python 3` · `🐧 Ubuntu no WSL 2` · `📦 sem dependências externas` · `🔒 dados 100% fictícios`

</div>

> ## 💬 Programar é transformar raciocínio em instruções que um computador consegue executar.

Material **complementar, independente e não oficial** para participantes do MBA em Big Data e Inteligência Artificial (FGV/SEPOL). Não substitui as atividades acadêmicas. [Leia o aviso](DISCLAIMER.md).

**Não é preciso saber programar.** Se você já conferiu um documento, comparou registros ou decidiu o que fazer primeiro, já praticou o raciocínio que vamos transformar em código.

---

## 📚 Conteúdo do curso

<table>
<tr>
<th width="50%">🟦 PARTE 1 · Do raciocínio ao primeiro programa<br/><sub>⏱️ aula mediada de 90 min · módulos 00–08</sub></th>
<th width="50%">🟩 PARTE 2 · Repetição e estruturas de dados<br/><sub>⏱️ 2 encontros de 90 min · módulos 09–13</sub></th>
</tr>
<tr>
<td valign="top">

| Módulo | Assuntos |
|---|---|
| [**00 · Boas-vindas**](00-boas-vindas/README.md) | pensamento computacional no dia a dia |
| [**01 · Universo computacional**](01-universo-computacional/README.md) | hardware, sistema operacional, cliente-servidor, VM, contêiner, nuvem |
| [**02 · Ambiente de execução**](02-ambiente-de-execucao/README.md) | GitHub, WSL, Ubuntu, terminal, `git clone`, primeiro programa, `git diff` |
| [**03 · Variáveis e tipos**](03-variaveis-e-tipos/README.md) | `int`, `float`, `str`, `bool`, `type()`, conversões, `=` × `==` |
| [**04 · Operadores**](04-operadores/README.md) | aritméticos (`+ - * / // %`), comparação, `True`/`False` |
| [**05 · Lógica e condicionais**](05-logica-e-condicionais/README.md) ⭐ | fluxograma, `if`/`elif`/`else`, `and`/`or`/`not` |
| [**06 · Aplicações práticas**](06-aplicacoes-praticas/README.md) | Inteligência, Gestão, Operacional, Perícia |
| [**07 · Dados e IA**](07-conexao-com-dados-e-ia/README.md) | dados → informação → apoio à decisão; regra × IA |
| [**08 · Próximos passos**](08-proximos-passos/README.md) | trilha de estudos |

**▶ [Começar a Parte 1](00-boas-vindas/README.md)** · [🗺️ Mapa](#parte-1--do-raciocínio-ao-primeiro-programa) · [🏋️ Exercícios](exercicios/README.md) · [🧑‍🏫 Roteiro](instrutor/ROTEIRO_90_MINUTOS.md)

</td>
<td valign="top">

| Módulo | Assuntos |
|---|---|
| [**09 · Repetição**](09-repeticao/README.md) ⭐ | `while`, `for`/`range()`, contador, acumulador, sentinela, teste de mesa, repetição sem fim |
| [**10 · Listas**](10-listas/README.md) | índice, `append`, `len`, percorrer, média, contar, maior, lista de listas |
| [**11 · Tuplas**](11-tuplas/README.md) | imutabilidade, desempacotar, lista de tuplas |
| [**12 · Dicionários**](12-dicionarios/README.md) | chave e valor, `in`, `get`, percorrer, contar, somar por categoria |
| [**13 · Do português ao Python**](13-do-portugues-ao-python/README.md) | tradução lado a lado, `input()` é texto, maiúsculas, mensagens de erro |

**▶ [Começar a Parte 2](09-repeticao/README.md)** · [🗺️ Mapa](#parte-2--repetição-e-estruturas-de-dados) · [🏋️ Exercícios](exercicios/PARTE_2.md) · [🧑‍🏫 Roteiro](instrutor/ROTEIRO_PARTE_2.md)

</td>
</tr>
</table>

---

## 🏫 Como esta aula funciona

![O GitHub é a sala de aula; o terminal é o laboratório](assets/ilustracoes/sala-de-aula-e-laboratorio.svg)

| 🏫 Sala de aula: **esta página no GitHub** | 🧪 Laboratório: **terminal Ubuntu (WSL 2)** |
|---|---|
| ilustrações, fluxogramas e códigos | os mesmos códigos, executados de verdade |
| a pergunta antes de executar | a alteração feita ao vivo |
| o resultado esperado, para conferir | `git diff` mostrando o que mudou |

> Sem Python instalado? Acompanhe só pelo GitHub: cada página mostra o código **e** o resultado esperado.

Em cada código, seguimos o mesmo ciclo: **ninguém executa antes de prever.**

![Prever, Executar, Observar, Explicar, Modificar](assets/ilustracoes/ciclo-prever-executar.svg)

---

# Parte 1 · Do raciocínio ao primeiro programa

`🟦 PARTE 1` · `⏱️ 90 min` · `módulos 00–08`

## 🗺️ O mapa da Parte 1

```mermaid
flowchart LR
    M0["00<br/>Boas-vindas"] --> M1["01<br/>Universo<br/>computacional"]
    M1 --> M2["02<br/>Ambiente de<br/>execução"]
    M2 --> M3["03<br/>Variáveis<br/>e tipos"]
    M3 --> M4["04<br/>Operadores"]
    M4 --> M5["05<br/>Lógica e<br/>condicionais"]
    M5 --> M6["06<br/>Aplicações<br/>práticas"]
    M6 --> M7["07<br/>Dados e IA"]
    M7 -.-> M8["08<br/>Próximos<br/>passos"]
```

| ⏱️ Tempo | Módulo | Pergunta que ele responde |
|---|---|---|
| 00–03 | [**00 · Boas-vindas**](00-boas-vindas/README.md) | Eu já penso computacionalmente? |
| 03–12 | [**01 · Universo computacional**](01-universo-computacional/README.md) | Onde vivem sistemas, servidores e a nuvem? |
| 12–20 | [**02 · Ambiente de execução**](02-ambiente-de-execucao/README.md) | Como um programa é executado? |
| 20–35 | [**03 · Variáveis e tipos**](03-variaveis-e-tipos/README.md) | Como o computador representa informações? |
| 35–45 | [**04 · Operadores**](04-operadores/README.md) | Como calcular e comparar? |
| 45–65 | [**05 · Lógica e condicionais**](05-logica-e-condicionais/README.md) ⭐ | Como descrever uma decisão? |
| 65–80 | [**06 · Aplicações práticas**](06-aplicacoes-praticas/README.md) | Como isso aparece no meu trabalho? |
| 80–90 | [**07 · Dados e IA**](07-conexao-com-dados-e-ia/README.md) | Onde isso me leva no MBA? |
| depois | [**08 · Próximos passos**](08-proximos-passos/README.md) | O que estudar em seguida? |

---

## 🚶 A jornada, parada por parada

Role a página para ter a visão do todo. Clique em **Abrir o módulo** para ver cada parada em detalhe.

## 00 · Você já está aqui

![Pensamento computacional num dia comum](assets/ilustracoes/pensamento-computacional-no-dia.svg)

Acordar, consultar a previsão do tempo, conferir documentos, comparar registros, definir prioridades: **condições, decisões, verificações, comparações, classificações**. Pensar computacionalmente é organizar problemas, informações e regras. Programar vem depois.

**[▶ Abrir o módulo 00](00-boas-vindas/README.md)**

> ⬇️ *Se o raciocínio já é seu, falta saber* **onde** *ele vai rodar...*

## 01 · O universo computacional

![Camadas do computador](assets/diagramas/camadas-computador.svg)

Do **hardware** ao **sistema operacional**, das **redes** aos **servidores**, das **máquinas virtuais** aos **contêineres** e à **nuvem**. Cada camada se apoia na de baixo. O Python é uma **aplicação** que conversa com o sistema operacional.

**[▶ Abrir o módulo 01](01-universo-computacional/README.md)**

> ⬇️ *Dentro de todo esse universo, onde entra o Python? No nosso caso, aqui:*

## 02 · Nosso ambiente de execução

![Windows, WSL 2, Ubuntu, Git e Python](assets/diagramas/ambiente-da-aula.svg)

Windows → WSL 2 → Ubuntu → terminal → Python. O **Git** registra versões, e o **GitHub** hospeda o repositório. **Não são a mesma coisa.** O primeiro programa:

```python
print("Bem-vindos ao universo da programação!")
print("Dados, tecnologia e inteligência.")
```

**[▶ Abrir o módulo 02](02-ambiente-de-execucao/README.md)**

> ⬇️ *O computador mostrou dois textos. Mas como ele guarda* **quantidades, medidas, nomes e confirmações**?

## 03 · Variáveis e tipos

![Recipientes e tipos de dados](assets/ilustracoes/recipientes-e-tipos.svg)

Água e óleo não se misturam, e dados de tipos diferentes também não. `int`, `float`, `str`, `bool`, `None`. Uma provocação:

```python
print(10 + 10)      # ?
print("10" + "10")  # ?
```

**[▶ Abrir o módulo 03](03-variaveis-e-tipos/README.md)** *(a resposta está lá)*

> ⬇️ *Com os dados representados, podemos* **calcular e comparar**...

## 04 · Operadores

![Operadores aritméticos e de comparação](assets/ilustracoes/operadores.svg)

`recebidos - processados` dá as pendências. `pendentes > 10` dá **`True` ou `False`**. Toda comparação é uma pergunta de sim ou não.

**[▶ Abrir o módulo 04](04-operadores/README.md)**

> ⬇️ *Uma resposta `True` sozinha não faz nada. O que fazer* **com** *ela?*

## 05 · Lógica e condicionais ⭐

![Anatomia do if/else](assets/ilustracoes/anatomia-do-if.svg)

Sair de casa vira um fluxograma, e o fluxograma vira `if`, `elif` e `else`. Condições se combinam com `and`, `or` e `not`. É o **núcleo da aula**.

```python
if pendencias == 0:
    print("Nenhuma pendência.")
elif pendencias <= 5:
    print("Até cinco pendências.")
else:
    print("Mais de cinco pendências.")
```

**[▶ Abrir o módulo 05](05-logica-e-condicionais/README.md)**

> ⬇️ *Dados + operadores + decisões = pequenos programas da rotina...*

## 06 · Aplicações práticas

![Entrada, processamento e saída](assets/diagramas/entrada-processamento-saida.svg)

| ⭐ Principal A | ⭐ Principal B | Complementar | Complementar |
|---|---|---|---|
| **Inteligência**: o registro está completo? | **Gestão**: quantas demandas pendentes? | **Operacional**: checklist de materiais | **Perícia**: conferência documental |

O programa **organiza a conferência**; o **profissional decide**.

**[▶ Abrir o módulo 06](06-aplicacoes-praticas/README.md)**

> ⬇️ *E quando forem milhares de registros, ou a regra não for óbvia?*

## 07 · Conexão com dados e IA

![Da regra à IA](assets/diagramas/da-regra-a-ia.svg)

Dados → organização → processamento → análise → informação → **apoio à decisão**. Um `if` **não é** Inteligência Artificial, mas é por onde tudo começa.

**[▶ Abrir o módulo 07](07-conexao-com-dados-e-ia/README.md)**

> ⬇️ *E depois desta aula?*

## 08 · Próximos passos

![Trilha de aprendizagem](assets/diagramas/trilha-de-aprendizagem.svg)

Listas → dicionários → repetição → funções → arquivos → CSV/JSON → bancos → APIs → pandas → visualização → Machine Learning → IA.

**[▶ Abrir o módulo 08](08-proximos-passos/README.md)**

> ⬇️ *A trilha começa com repetição, listas e dicionários. É a Parte 2.*

---

# Parte 2 · Repetição e estruturas de dados

`🟩 PARTE 2` · `⏱️ 2 × 90 min` · `módulos 09–13`

Na Parte 1, o programa andava em linha reta e fazia bifurcações (`if`). Na Parte 2 ele ganha **voltas** (repetição) e **memória para vários valores** (listas, tuplas e dicionários). No fim, você traduz o **português estruturado** para Python e aprende a **ler mensagens de erro**.

```mermaid
flowchart LR
    P1["Parte 1<br/>sequência e decisão"] --> M9["09<br/>Repetição"]
    M9 --> M10["10<br/>Listas"]
    M10 --> M11["11<br/>Tuplas"]
    M11 --> M12["12<br/>Dicionários"]
    M12 --> M13["13<br/>Do português<br/>ao Python"]
    M13 -.-> EX["🏋️ Exercícios<br/>da Parte 2"]
```

| ⏱️ Tempo | Módulo | Pergunta que ele responde |
|---|---|---|
| 45 min | [**09 · Repetição**](09-repeticao/README.md) ⭐ | Como repetir sem copiar código, e quando parar? |
| 40 min | [**10 · Listas**](10-listas/README.md) | Como guardar e percorrer vários valores? |
| 20 min | [**11 · Tuplas**](11-tuplas/README.md) | Como manter juntos valores que formam um registro? |
| 35 min | [**12 · Dicionários**](12-dicionarios/README.md) | Como buscar pelo nome do campo, contar e somar por categoria? |
| 30 min | [**13 · Do português ao Python**](13-do-portugues-ao-python/README.md) | Como traduzir o algoritmo e entender os erros? |
| depois | [**🏋️ Exercícios da Parte 2**](exercicios/PARTE_2.md) | Consigo resolver sozinho? |

## 09 · Repetição ⭐

![Anatomia do while: início, condição e atualização](assets/ilustracoes/anatomia-do-while.svg)

Conferir uma pilha de documentos é repetir: *enquanto* houver documento, pegue, confira, separe. Em Python, `while` repete **enquanto** a condição for verdadeira; `for ... in range()` repete um número **conhecido** de vezes. **Contador** e **acumulador** contam e somam; o **teste de mesa** confere tudo no papel.

```python
soma = 0
for numero in range(1, 6):
    soma = soma + numero
print("Soma de 1 a 5:", soma)
```

**[▶ Abrir o módulo 09](09-repeticao/README.md)**

> ⬇️ *Somamos os valores, mas eles se perderam. Como guardá-los?*

## 10 · Listas

![Lista como fileira de escaninhos numerados](assets/ilustracoes/lista-escaninhos.svg)

Uma lista guarda vários valores **em ordem**, numa única variável. O índice começa em **0**; `append` acrescenta; `len` conta. Com repetição: média, contagem, maior valor e até **tabelas** (lista de listas).

**[▶ Abrir o módulo 10](10-listas/README.md)**

> ⬇️ *E para manter nome e nota sempre juntos?*

## 11 · Tuplas

`("PR-0042", "2026-12-01", "Unidade Alfa")`: um registro **imutável**. Desempacotar (`protocolo, data, unidade = registro`) e listas de tuplas formam tabelas legíveis.

**[▶ Abrir o módulo 11](11-tuplas/README.md)**

> ⬇️ *E se cada valor tivesse uma etiqueta com nome?*

## 12 · Dicionários

![Contar com dicionário: cada tipo vira uma chave](assets/ilustracoes/contar-com-dicionario.svg)

`{"unidade": "Alfa", "pendencias": 3}`: busca **pela chave**. É a ferramenta para **contar por tipo** e **somar por categoria**, o "agrupar" que as ferramentas de dados fazem.

**[▶ Abrir o módulo 12](12-dicionarios/README.md)**

> ⬇️ *Hora de juntar tudo e traduzir com segurança.*

## 13 · Do português estruturado ao Python

![Como ler uma mensagem de erro do Python](assets/ilustracoes/anatomia-do-erro.svg)

`enquanto → while`, `para → for`, `adicionar → append`, `tamanho → len`. As armadilhas: `input()` devolve texto, maiúsculas importam, o bloco é o recuo. E quando der erro: **leia a última linha**.

**[▶ Abrir o módulo 13](13-do-portugues-ao-python/README.md)** · **[🏋️ Exercícios da Parte 2](exercicios/PARTE_2.md)**

---

## 🧪 Execute no seu Ubuntu

Uma vez, para obter o material:

```bash
git clone https://github.com/eduardoandradej/python-do-raciocinio-a-execucao.git
cd python-do-raciocinio-a-execucao
bash ambiente/verificar_ambiente.sh
```

Depois, **sempre a partir da raiz do repositório**:

```bash
python3 02-ambiente-de-execucao/primeiro_programa.py
```

Não há dependências externas. Depois de clonados, os scripts funcionam **sem internet**. Para instalar WSL, Ubuntu, Git e Python, veja [ambiente/README.md](ambiente/README.md).

---

## 📚 Recursos

| Para quem | Material |
|---|---|
| 🎓 Participantes | [Exercícios da Parte 1](exercicios/README.md) · [Exercícios da Parte 2](exercicios/PARTE_2.md) · [Gabaritos](exercicios/gabaritos/README.md) · [Preparar o ambiente](ambiente/README.md) |
| 🧑‍🏫 Instrutor | [Roteiro de 90 minutos](instrutor/ROTEIRO_90_MINUTOS.md) · [Roteiro da Parte 2](instrutor/ROTEIRO_PARTE_2.md) · [Guia de mediação](instrutor/GUIA_DE_MEDIACAO.md) · [Perguntas para a turma](instrutor/PERGUNTAS_PARA_A_TURMA.md) · [Comandos da aula](instrutor/COMANDOS_AULA.md) · [Checklist pré-aula](instrutor/CHECKLIST_PRE_AULA.md) |
| 🔍 Manutenção | [Validação](VALIDACAO.md) · [CLAUDE.md](CLAUDE.md) · [AGENTS.md](AGENTS.md) · [Aviso](DISCLAIMER.md) |

> ℹ️ A pasta `instrutor/` e os gabaritos ficam visíveis para quem tem acesso ao repositório. **Ela não é um controle de acesso.** Se quiser mantê-los reservados, guarde-os em um repositório privado separado.

<div align="center">

**[▶ Começar pelo módulo 00](00-boas-vindas/README.md)**

<sub>Material educacional independente · Licença Apache 2.0 · Todos os exemplos são fictícios</sub>

</div>
