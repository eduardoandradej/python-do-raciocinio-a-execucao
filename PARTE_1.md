<div align="center">

[🏠 Início](README.md) · **🟦 Parte 1** · [🟩 Parte 2 →](PARTE_2.md)

</div>

# 🟦 Parte 1 · Do raciocínio ao primeiro programa

`módulos 00–08` · dados, operadores e decisões: do raciocínio do dia a dia ao primeiro programa em Python.


> 🕵️ **Laboratório virtual:** pratique no Colab com uma só história, o [Caso Rio Morto](colab/README.md). Os módulos 00–08 aparecem nos capítulos 00 a 02 e 09 a 10; cada módulo indica o seu capítulo.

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

| Módulo | Pergunta que ele responde |
|---|---|
| [**00 · Boas-vindas**](00-boas-vindas/README.md) | Eu já penso computacionalmente? |
| [**01 · Universo computacional**](01-universo-computacional/README.md) | Onde vivem sistemas, servidores e a nuvem? |
| [**02 · Ambiente de execução**](02-ambiente-de-execucao/README.md) | Como um programa é executado? |
| [**03 · Variáveis e tipos**](03-variaveis-e-tipos/README.md) | Como o computador representa informações? |
| [**04 · Operadores**](04-operadores/README.md) | Como calcular e comparar? |
| [**05 · Lógica e condicionais**](05-logica-e-condicionais/README.md) ⭐ | Como descrever uma decisão? |
| [**06 · Aplicações práticas**](06-aplicacoes-praticas/README.md) | Como isso aparece no meu trabalho? |
| [**07 · Dados e IA**](07-conexao-com-dados-e-ia/README.md) | Onde isso me leva no MBA? |
| [**08 · Próximos passos**](08-proximos-passos/README.md) | O que estudar em seguida? |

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

> ➡️ *A trilha começa com repetição, listas e dicionários. É a [Parte 2](PARTE_2.md).*

---

<div align="center">

**[▶ Começar pelo módulo 00](00-boas-vindas/README.md)** · [🏋️ Exercícios da Parte 1](exercicios/README.md) · [🟩 Parte 2 →](PARTE_2.md)

[🏠 Voltar ao início](README.md)

</div>
