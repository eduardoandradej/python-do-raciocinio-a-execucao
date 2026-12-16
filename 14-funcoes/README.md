<div align="center">

[🏠 Início](../README.md) · [🟩 Parte 2](../PARTE_2.md) · [← 13 Do português ao Python](../13-do-portugues-ao-python/README.md) · **14 Funções** · [🏋️ Exercícios da Parte 2 →](../exercicios/PARTE_2.md) · [🕵️ Colab: cap. 11](../colab/README.md#capítulo-11--cada-passo-uma-função)

`🟩🟩🟩🟩🟩🟩 Parte 2 · módulo 14 de 14`

</div>

# 14 · Funções: cada passo do algoritmo, um nome

> **Objetivo:** criar funções com `def`, chamá-las com argumentos, devolver resultados com `return`, combinar funções com decisão e repetição, entender por que **`print` não é `return`** e **testar** cada função com `assert`.

> ℹ️ A notação em português estruturado (`função`, `retorne`) é uma das possíveis; a usada em aula pode ser diferente. O que importa é a **correspondência de ideias**.

<details>
<summary>🧭 <b>Onde estamos</b> (clique para abrir)</summary>

Até aqui cada programa era **uma sequência única** de linhas. Com funções, cada passo do algoritmo ganha um **nome**, pode ser **testado sozinho** e **reaproveitado** em outros programas.

```mermaid
flowchart LR
    A["09<br/>repetição"] --> B["10–12<br/>listas, tuplas,<br/>dicionários"] --> C["13<br/>português<br/>→ Python"] --> D["14<br/>funções"]:::agora --> E["🏋️<br/>exercícios"]
    classDef agora fill:#F2B705,stroke:#0F2A4A,color:#0F172A
```

</details>

---

## 🏠 Você já usa procedimentos com nome

Na rotina, ninguém descreve de novo, a cada vez, como **conferir um registro**: o procedimento tem um **nome**, recebe **o que precisa** (o registro) e entrega **um resultado** (completo ou não). Função é isso: um procedimento com nome, entradas e resultado.

![Anatomia da função: def, parâmetros, corpo, return e chamada](../assets/ilustracoes/anatomia-da-funcao.svg)

---

## 🧰 Funções que você já usou · [01_funcoes_que_voce_ja_usou.py](01_funcoes_que_voce_ja_usou.py)

`print`, `len`, `max`, `round`, `int`, `input`: todas são funções. O padrão é sempre o mesmo: **nome**, **parênteses** e os **valores** que ela recebe.

```python
tempos = [42, 35, 58, 27]

print(len(tempos))           # len recebe a lista e devolve quantos itens há
print(max(tempos))           # max devolve o maior valor
print(round(3.14159, 2))     # round recebe DOIS valores: o número e as casas decimais
print(int("12") + 1)         # int recebe um texto e devolve um número

quantidade = len(tempos)     # o valor devolvido pode ser guardado numa variável
print("Atendimentos:", quantidade)
```

```bash
python3 14-funcoes/01_funcoes_que_voce_ja_usou.py
```

<details>
<summary>👀 <b>Resultado esperado</b></summary>

```text
4
58
3.14
13
Atendimentos: 4
```

</details>

---

## ✍️ Criar e chamar uma função · [02_criar_e_chamar.py](02_criar_e_chamar.py)

| Português estruturado | Python |
|---|---|
| `função media(nota1, nota2):` | `def media(nota1, nota2):` |
| `    resultado = (nota1 + nota2) / 2` | `    resultado = (nota1 + nota2) / 2` |
| `    retorne resultado` | `    return resultado` |
| `escreva(media(7, 9))` | `print(media(7, 9))` |

```python
def media(nota1, nota2):          # def: cria a função; nota1 e nota2 são os PARÂMETROS
    resultado = (nota1 + nota2) / 2
    return resultado              # return: devolve o valor para quem chamou

# Até aqui nada foi calculado: def só ENSINA o Python a fazer.
print("Função criada.")

print(media(7, 9))                # chamada: 7 e 9 são os ARGUMENTOS
print(media(6, 6.5))
m = media(10, 5)                  # o valor devolvido pode ser guardado
print("Média guardada:", m)
```

```bash
python3 14-funcoes/02_criar_e_chamar.py
```

<details>
<summary>👀 <b>Resultado esperado</b></summary>

```text
Função criada.
8.0
6.25
Média guardada: 7.5
```

</details>

| Termo | O que é | No exemplo |
|---|---|---|
| **definição** | o `def` com o corpo recuado | `def media(nota1, nota2): ...` |
| **parâmetro** | nome que recebe um valor, na definição | `nota1`, `nota2` |
| **chamada** | usar a função | `media(7, 9)` |
| **argumento** | valor enviado na chamada | `7`, `9` |
| **valor de retorno** | o que o `return` devolve | `8.0` |

> 🤔 **Pergunta:** a primeira linha da saída é `Função criada.`, e não um número. Por quê?

<details>
<summary>💡 <b>Resposta</b></summary>

O `def` **não executa** o cálculo: só guarda a receita com o nome `media`. O cálculo acontece quando a função é **chamada**, nas linhas seguintes.

</details>

> ✏️ **Mudança ao vivo:** acrescente `print(media(8, 8))` no fim. Antes de executar, diga o que vai aparecer.

---

## 🔢 Vários parâmetros · [03_varios_parametros.py](03_varios_parametros.py)

Os argumentos entram nos parâmetros **pela ordem**. Trocar a ordem não dá erro, mas dá **resultado errado**.

```python
def percentual(parte, total):
    return round(parte / total * 100, 1)

print(percentual(9, 12))              # 9 de 12 campos preenchidos
print(percentual(12, 9))              # ordem trocada: o resultado não faz sentido
print(percentual(total=12, parte=9))  # com o nome do parâmetro, a ordem deixa de importar

def minutos(horas, mins):
    return horas * 60 + mins

intervalo = minutos(7, 40) - minutos(6, 10)
print("Intervalo:", intervalo, "minutos")
```

```bash
python3 14-funcoes/03_varios_parametros.py
```

<details>
<summary>👀 <b>Resultado esperado</b></summary>

```text
75.0
133.3
75.0
Intervalo: 90 minutos
```

</details>

> 💡 `minutos(7, 40) - minutos(6, 10)` usa a **mesma** função duas vezes: é a conversão do módulo 04, escrita uma única vez.

---

## 🔀 Uma função com decisão · [04_funcao_com_decisao.py](04_funcao_com_decisao.py)

| Português estruturado | Python |
|---|---|
| `função situacao(nota, frequencia):` | `def situacao(nota, frequencia):` |
| `    se (nota >= 7) e (frequencia >= 75):` | `    if (nota >= 7) and (frequencia >= 75):` |
| `        retorne "aprovado"` | `        return "aprovado"` |
| `    senão:` | `    else:` |
| `        retorne "reprovado"` | `        return "reprovado"` |

```python
def media(nota1, nota2):
    return (nota1 + nota2) / 2

def situacao(nota, frequencia):
    if (nota >= 7) and (frequencia >= 75):
        return "aprovado"
    else:
        return "reprovado"

print(situacao(8, 80))
print(situacao(8, 60))
print(situacao(media(7, 9), 90))      # o argumento é o resultado de outra função
```

```bash
python3 14-funcoes/04_funcao_com_decisao.py
```

<details>
<summary>👀 <b>Resultado esperado</b></summary>

```text
aprovado
reprovado
aprovado
```

</details>

> 💡 O `return` **termina** a função: depois dele, nenhuma linha da função é executada. Na última chamada, `media(7, 9)` é calculada **primeiro** e devolve `8.0`, que vira o argumento `nota`.

---

## 🔁 Uma função com repetição · [05_funcao_com_repeticao.py](05_funcao_com_repeticao.py)

```python
def soma(numeros):
    total = 0
    for numero in numeros:
        total = total + numero
    return total                      # recuo do for: só depois de percorrer a lista toda

print(soma([7, 9, 5, 8]))
print(soma([]))                       # lista vazia: o for não dá nenhuma volta
```

```bash
python3 14-funcoes/05_funcao_com_repeticao.py
```

<details>
<summary>👀 <b>Resultado esperado</b></summary>

```text
29
0
```

</details>

> 🤔 **Pergunta:** e se o `return total` estivesse recuado **dentro** do `for` (8 espaços)?

<details>
<summary>💡 <b>Resposta</b></summary>

A função terminaria na **primeira volta** e `soma([7, 9, 5, 8])` devolveria `7`. O recuo decide **quando** o `return` acontece: dentro do laço, na primeira volta; fora, depois de percorrer tudo.

</details>

---

## 🧩 Uma função que chama outra · [06_funcao_que_chama_outra.py](06_funcao_que_chama_outra.py)

```python
def soma(numeros):
    total = 0
    for numero in numeros:
        total = total + numero
    return total

def media_lista(numeros):
    if len(numeros) == 0:
        return 0
    return soma(numeros) / len(numeros)   # usa a função soma

tempos = [42, 35, 58, 27]
print("Soma:", soma(tempos))
print("Média:", media_lista(tempos))
print("Média de lista vazia:", media_lista([]))
```

```bash
python3 14-funcoes/06_funcao_que_chama_outra.py
```

<details>
<summary>👀 <b>Resultado esperado</b></summary>

```text
Soma: 162
Média: 40.5
Média de lista vazia: 0
```

</details>

```mermaid
flowchart LR
    P["programa<br/>media_lista(tempos)"] --> M["media_lista"]
    M -->|"chama"| S["soma"]
    S -->|"devolve 162"| M
    M -->|"devolve 162 / 4 = 40.5"| P
```

> 💡 O teste `len(numeros) == 0` evita a divisão por zero (`ZeroDivisionError`, módulo 13) quando a lista está vazia.

---

## 🖨️ `print` não é `return` · [07_print_nao_e_return.py](07_print_nao_e_return.py)

```python
def dobro_mostra(x):
    print(x * 2)          # mostra, mas não devolve nada

def dobro_devolve(x):
    return x * 2          # devolve; quem chamou decide o que fazer

a = dobro_mostra(5)       # aparece 10 na tela...
print("a =", a)           # ...mas a guardou None ("nada")

b = dobro_devolve(5)      # nada aparece na tela...
print("b =", b)           # ...e b guardou 10
print("b + 1 =", b + 1)   # com o valor devolvido dá para continuar calculando
```

```bash
python3 14-funcoes/07_print_nao_e_return.py
```

<details>
<summary>👀 <b>Resultado esperado</b></summary>

```text
10
a = None
b = 10
b + 1 = 11
```

</details>

| | `print(...)` | `return ...` |
|---|---|---|
| O que faz | **mostra** na tela | **devolve** o valor a quem chamou |
| O valor pode ser guardado? | não (a função devolve `None`) | sim: `b = dobro_devolve(5)` |
| Para que serve | conversar com quem lê | entregar o resultado ao programa |

> ✏️ **Mudança ao vivo:** acrescente `print(a + 1)` no fim e execute. Leia a última linha: `TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'`. O `None` não soma.

---

## 📦 As variáveis de dentro ficam dentro · [08_variaveis_de_dentro.py](08_variaveis_de_dentro.py)

```python
def calcular_total(valores):
    total = 0                 # total existe só DENTRO da função
    for v in valores:
        total = total + v
    return total

resultado = calcular_total([3, 4, 5])
print("resultado =", resultado)

total = 100                   # outro total, AQUI FORA: não se mistura com o de dentro
print("calcular_total([1, 1]) =", calcular_total([1, 1]))
print("total aqui fora continua:", total)
```

```bash
python3 14-funcoes/08_variaveis_de_dentro.py
```

<details>
<summary>👀 <b>Resultado esperado</b></summary>

```text
resultado = 12
calcular_total([1, 1]) = 2
total aqui fora continua: 100
```

</details>

> 💡 Cada chamada cria um espaço próprio para `total` e os parâmetros; quando a função termina, esse espaço é descartado. Para levar um valor **para fora**, use `return`.

> ✏️ **Mudança ao vivo:** apague as linhas a partir de `total = 100` e escreva `print(total)`. Resultado: `NameError: name 'total' is not defined`.

---

## 🪜 Cada passo do algoritmo, uma função · [09_cada_passo_uma_funcao.py](09_cada_passo_uma_funcao.py)

Situação fictícia: conferir se registros de protocolo têm os **campos obrigatórios** preenchidos. Primeiro o algoritmo em português; depois, **uma função por passo**.

```mermaid
flowchart TD
    A["1 · registro_completo(registro)<br/>todos os campos preenchidos?"] --> B["2 · contar_completos(lista)<br/>quantos estão completos?"]
    B --> C["3 · percentual(parte, total)<br/>quanto isso representa?"]
    C --> D["4 · escrever_resumo(lista)<br/>mostra o resumo e o que conferir"]
```

```python
CAMPOS = ["protocolo", "unidade", "data"]

registros = [
    {"protocolo": "PR-0101", "unidade": "Alfa", "data": "05/10/2026"},
    {"protocolo": "PR-0102", "unidade": "", "data": "05/10/2026"},
    {"protocolo": "PR-0103", "unidade": "Beta", "data": "06/10/2026"},
    {"protocolo": "PR-0104", "unidade": "Beta", "data": ""},
]

def registro_completo(registro):                       # passo 1
    for campo in CAMPOS:
        if registro.get(campo, "") == "":
            return False
    return True

def contar_completos(lista):                           # passo 2
    contador = 0
    for registro in lista:
        if registro_completo(registro):
            contador = contador + 1
    return contador

def percentual(parte, total):                          # passo 3
    if total == 0:
        return 0.0
    return round(parte / total * 100, 1)

def escrever_resumo(lista):                            # passo 4
    completos = contar_completos(lista)
    print("Registros:", len(lista))
    print("Completos:", completos)
    print("Percentual completo:", percentual(completos, len(lista)), "%")
    for registro in lista:
        if not registro_completo(registro):
            print("Conferir:", registro["protocolo"])

escrever_resumo(registros)
```

```bash
python3 14-funcoes/09_cada_passo_uma_funcao.py
```

<details>
<summary>👀 <b>Resultado esperado</b></summary>

```text
Registros: 4
Completos: 2
Percentual completo: 50.0 %
Conferir: PR-0102
Conferir: PR-0104
```

</details>

> 💡 `registro_completo` devolve `False` **assim que** encontra um campo vazio: o `return` dentro do `for` aqui é **de propósito**. O `return True` só é alcançado quando nenhum campo está vazio.

> ⚖️ O programa indica registros **a conferir**; não decide nada sobre eles. A conferência e a correção continuam com quem é responsável pelo registro.

---

## ✅ Testar a função: `assert` · [10_testar_com_assert.py](10_testar_com_assert.py)

Uma função pequena pode ser **conferida com valores conhecidos**, como no teste de mesa. `assert condição` não faz nada se a condição for `True` e **para o programa** com `AssertionError` se for `False`.

```python
def soma(numeros):
    total = 0
    for numero in numeros:
        total = total + numero
    return total

def situacao(nota, frequencia):
    if (nota >= 7) and (frequencia >= 75):
        return "aprovado"
    else:
        return "reprovado"

# assert <condição>: se for True, segue em silêncio; se for False, para com AssertionError.
assert soma([7, 9, 5, 8]) == 29
assert soma([]) == 0
assert situacao(8, 80) == "aprovado"
assert situacao(8, 60) == "reprovado"
assert situacao(7, 75) == "aprovado"      # caso de fronteira: exatamente no limite
print("Todos os testes passaram.")
```

```bash
python3 14-funcoes/10_testar_com_assert.py
```

<details>
<summary>👀 <b>Resultado esperado</b></summary>

```text
Todos os testes passaram.
```

</details>

> ✏️ **Mudança ao vivo:** troque `>=` por `>` em `situacao` e execute. O teste de **fronteira** (`7` e `75`) falha com `AssertionError`. Bons testes incluem o caso comum, o caso vazio e o caso **no limite**.

---

## 🧐 Qual é a saída?

Preveja **antes** de abrir a resposta.

```python
def f(x):
    if x > 10:
        return "alto"
    return "baixo"
    print("fim")

print(f(15))
print(f(3))
print(f(10))
```

<details>
<summary>💡 <b>Resposta</b></summary>

```text
alto
baixo
baixo
```

`f(10)`: `10 > 10` é falso, então devolve `"baixo"`. E `print("fim")` **nunca** aparece: está depois de um `return`.

</details>

---

## ⚠️ Erros comuns com funções

| Sintoma (última linha) | Causa provável | Correção |
|---|---|---|
| `NameError: name 'media' is not defined` | Chamou a função **antes** do `def` (ou escreveu o nome diferente) | Defina antes de chamar; confira maiúsculas e acentos |
| `TypeError: media() missing 1 required positional argument: 'nota2'` | Faltou argumento na chamada: `media(7)` | Envie um valor para cada parâmetro |
| `TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'` | A função não tem `return` (ou usa `print` no lugar) e devolveu `None` | Use `return` para devolver o valor |
| Resultado parcial, sem erro (ex.: `soma` devolve `7`) | `return` recuado **dentro** do `for` | Alinhe o `return` com o `for` |
| `IndentationError: expected an indented block after function definition on line 1` | Corpo da função sem recuo | Recue o corpo (4 espaços) |
| `NameError: name 'total' is not defined` | Usou fora uma variável que só existe dentro da função | Devolva com `return` e guarde: `total = calcular(...)` |
| Aparece `<function media at 0x...>` | Esqueceu os parênteses: `print(media)` | Chame com parênteses e argumentos: `media(7, 9)` |

---

<details>
<summary>📌 <b>Resumo em uma tela</b></summary>

- `def nome(parametros):` + corpo **recuado** cria a função; ela só trabalha quando é **chamada**: `nome(argumentos)`.
- Os argumentos entram nos parâmetros **pela ordem** (ou pelo nome: `percentual(total=12, parte=9)`).
- `return` **devolve** o valor e **encerra** a função. Sem `return`, a função devolve `None`.
- **`print` mostra; `return` entrega.** Para continuar calculando, use `return`.
- Variáveis criadas dentro da função **ficam dentro**.
- Funções podem ter decisão, repetição e chamar outras funções: **cada passo do algoritmo, uma função**.
- Teste com valores conhecidos: `assert funcao(entrada) == esperado`, incluindo o caso vazio e o caso no limite.

</details>

### ➡️ E agora?

Pratique com os [🏋️ exercícios da Parte 2](../exercicios/PARTE_2.md) (P2-21 a P2-25 são de funções). Quando for pedir ajuda a uma ferramenta de IA para escrever uma função, descreva **o algoritmo passo a passo**, confira cada linha devolvida e **teste com valores conhecidos** antes de usar; nunca cole dados reais ou pessoais no pedido. O [manual de apoio](../manual/README.md) mostra como organizar esse trabalho no VS Code.

> 🕵️ **No laboratório virtual (Caso Lago Feio):** este conteúdo aparece no **Capítulo 11 · Cada passo, uma função**, com a história continuando de onde parou. [▶️ Abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/11_cada_passo_uma_funcao.ipynb) · [📖 Ler o capítulo no GitHub](../colab/README.md#capítulo-11--cada-passo-uma-função)

<div align="center">

[← 13 Do português ao Python](../13-do-portugues-ao-python/README.md) · [🏠 Início](../README.md) · [🟩 Parte 2](../PARTE_2.md) · **[🏋️ Exercícios da Parte 2 →](../exercicios/PARTE_2.md)**

</div>
