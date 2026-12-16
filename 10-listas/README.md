<div align="center">

[🏠 Início](../README.md) · [🟩 Parte 2](../PARTE_2.md) · [← 09 Repetição](../09-repeticao/README.md) · **10 Listas** · [11 Tuplas →](../11-tuplas/README.md) · [🕵️ Colab: cap. 04](../colab/README.md#capítulo-04--os-primeiros-registros)

`🟩🟩⬜⬜⬜⬜ Parte 2 · módulo 10 de 14`

</div>

# 10 · Listas: guardar vários valores

> **Objetivo:** guardar uma **coleção de valores** numa única variável, acessá-los pela **posição** e combiná-los com a **repetição** do módulo 09 para somar, contar e encontrar o maior.

---

## 🗄️ Uma fileira de escaninhos

Uma variável comum é **uma gaveta**. Uma lista é **uma fileira de gavetas numeradas**, e a numeração começa em **zero**.

![Lista como fileira de escaninhos numerados](../assets/ilustracoes/lista-escaninhos.svg)

| Português estruturado | Python |
|---|---|
| `unidades = ["Alfa", "Bravo"]` | `unidades = ["Alfa", "Bravo"]` |
| `escreva(unidades[0])` | `print(unidades[0])` |
| `lista.adicionar(valor)` | `lista.append(valor)` |
| `tamanho(lista)` | `len(lista)` |

### ▶️ Criar, ler pelo índice e alterar · [01_criar_e_indice.py](01_criar_e_indice.py)

```python
unidades = ["Alfa", "Bravo", "Charlie", "Delta"]     # nomes fictícios

print(unidades)
print(unidades[0])      # primeiro -> Alfa
print(unidades[2])      # terceiro -> Charlie
print(unidades[-1])     # último   -> Delta (índice negativo conta do fim)

# Alterar um valor: basta atribuir na posição
unidades[1] = "Bravo-2"
print(unidades)

# Uma lista de números
pendencias_por_dia = [4, 7, 2, 9, 5]
print("Pendências no 4º dia:", pendencias_por_dia[3])
```

> 🔮 **Antes de executar, preveja:** o que `unidades[2]` mostra? E `pendencias_por_dia[3]`?

```bash
python3 10-listas/01_criar_e_indice.py
```

<details>
<summary>👀 <b>Resultado esperado</b></summary>

```text
['Alfa', 'Bravo', 'Charlie', 'Delta']
Alfa
Charlie
Delta
['Alfa', 'Bravo-2', 'Charlie', 'Delta']
Pendências no 4º dia: 9
```

</details>

> 💡 O **4º dia** está no **índice 3**. Posição humana = índice + 1. Essa é a confusão mais comum com listas.

> ✏️ **Mudança ao vivo:** acrescente `print(unidades[10])` e execute. Leia a **última linha** da mensagem: `IndexError: list index out of range`. Depois apague a linha.

---

## ➕ Lista vazia, `append()` e `len()`

Muitas vezes a lista **começa vazia** e vai sendo preenchida, por exemplo **dentro de uma repetição**.

### ▶️ Executar · [02_adicionar_e_tamanho.py](02_adicionar_e_tamanho.py)

```python
protocolos = []                          # lista vazia
print("Tamanho inicial:", len(protocolos))

protocolos.append("PR-0001")
protocolos.append("PR-0002")
protocolos.append("PR-0003")
print(protocolos)
print("Tamanho agora:", len(protocolos))

# Montar uma lista com repetição: os quadrados de 1 a 5
quadrados = []
for numero in range(1, 6):
    quadrados.append(numero * numero)
print("Quadrados:", quadrados)
```

```bash
python3 10-listas/02_adicionar_e_tamanho.py
```

<details>
<summary>👀 <b>Resultado esperado</b></summary>

```text
Tamanho inicial: 0
['PR-0001', 'PR-0002', 'PR-0003']
Tamanho agora: 3
Quadrados: [1, 4, 9, 16, 25]
```

</details>

```mermaid
flowchart LR
    A["quadrados = []"] --> B{"próximo número<br/>de range(1, 6)?"}
    B -->|há| C["quadrados.append(numero * numero)"]
    C --> B
    B -->|acabou| D["print(quadrados)"]
```

---

## 🚶 Percorrer uma lista · [03_percorrer.py](03_percorrer.py)

O `for` do módulo 09 não serve só para `range()`: ele **visita cada valor da lista**, na ordem.

```python
unidades = ["Alfa", "Bravo", "Charlie"]

for unidade in unidades:
    print("Conferindo a unidade", unidade)

# Quando precisamos também da POSIÇÃO, percorremos os índices:
for i in range(len(unidades)):
    print("Posição", i, "->", unidades[i])
```

```bash
python3 10-listas/03_percorrer.py
```

<details>
<summary>👀 <b>Resultado esperado</b></summary>

```text
Conferindo a unidade Alfa
Conferindo a unidade Bravo
Conferindo a unidade Charlie
Posição 0 -> Alfa
Posição 1 -> Bravo
Posição 2 -> Charlie
```

</details>

| Forma | Quando usar |
|---|---|
| `for valor in lista:` | Preciso só dos **valores** (o mais comum) |
| `for i in range(len(lista)):` | Preciso da **posição** também (ou de duas listas "em paralelo") |

---

## 📊 Média, contagem e maior valor · [04_media_contar_maior.py](04_media_contar_maior.py)

Agora o **acumulador** e o **contador** do módulo 09 trabalham sobre uma lista. Notas fictícias de uma capacitação:

```python
notas = [8.5, 6.0, 9.5, 7.0, 5.5]

# Soma e média: acumulador
soma = 0
for nota in notas:
    soma = soma + nota
media = soma / len(notas)
print("Média:", media)

# Contar: quantas notas são 7 ou mais?
aprovadas = 0
for nota in notas:
    if nota >= 7:
        aprovadas = aprovadas + 1
print("Notas 7 ou mais:", aprovadas)

# O maior valor: comece pelo primeiro e compare com cada um
maior = notas[0]
for nota in notas:
    if nota > maior:
        maior = nota
print("Maior nota:", maior)

# O Python também tem funções prontas para isso:
print("Com funções prontas:", sum(notas) / len(notas), max(notas), min(notas))
```

```bash
python3 10-listas/04_media_contar_maior.py
```

<details>
<summary>👀 <b>Resultado esperado</b></summary>

```text
Média: 7.3
Notas 7 ou mais: 3
Maior nota: 9.5
Com funções prontas: 7.3 9.5 5.5
```

</details>

### 📝 Teste de mesa do "maior"

| volta | `nota` | `nota > maior`? | `maior` |
|---|---|---|---|
| início | — | — | `8.5` |
| 1 | `8.5` | ❌ | `8.5` |
| 2 | `6.0` | ❌ | `8.5` |
| 3 | `9.5` | ✅ | `9.5` |
| 4 | `7.0` | ❌ | `9.5` |
| 5 | `5.5` | ❌ | `9.5` |

> 🤔 **Pergunta:** por que `maior` começa com `notas[0]` e não com `0`? E se todas as notas fossem negativas (por exemplo, variações de estoque)?

<details>
<summary>💡 <b>Resposta</b></summary>

Começando com `0`, uma lista só de negativos daria `0` como "maior", um valor que nem está na lista. Começar pelo primeiro elemento garante que a resposta é **um dos valores reais**.

</details>

> 💡 Fazer "na mão" primeiro mostra **o raciocínio**; `sum()`, `max()` e `min()` mostram que **o Python já traz isso pronto**. Os dois caminhos dão o mesmo resultado.

---

## 🧮 Lista de listas: uma tabela · [05_lista_de_listas.py](05_lista_de_listas.py)

Uma lista pode guardar **outras listas**. Cada lista interna é uma **linha**, e o acesso usa **dois índices**: `tabela[linha][coluna]`.

![Lista de listas como tabela de linhas e colunas](../assets/ilustracoes/lista-de-listas-tabela.svg)

```python
notas = [
    [8.0, 7.5, 9.0],     # linha 0 -> Participante A
    [6.0, 5.5, 7.0],     # linha 1 -> Participante B
    [9.5, 9.0, 8.5],     # linha 2 -> Participante C
]

print("Participante B, 3ª avaliação:", notas[1][2])

# Repetição dentro de repetição: percorrer linhas e, dentro de cada linha, as colunas
for linha in range(len(notas)):
    for coluna in range(len(notas[linha])):
        print("linha", linha, "coluna", coluna, "->", notas[linha][coluna])

# A média de cada pessoa
nomes = ["A", "B", "C"]
for i in range(len(notas)):
    soma = 0
    for nota in notas[i]:
        soma = soma + nota
    print("Média do participante", nomes[i], "=", round(soma / len(notas[i]), 2))
```

```bash
python3 10-listas/05_lista_de_listas.py
```

<details>
<summary>👀 <b>Resultado esperado</b></summary>

```text
Participante B, 3ª avaliação: 7.0
linha 0 coluna 0 -> 8.0
linha 0 coluna 1 -> 7.5
linha 0 coluna 2 -> 9.0
linha 1 coluna 0 -> 6.0
linha 1 coluna 1 -> 5.5
linha 1 coluna 2 -> 7.0
linha 2 coluna 0 -> 9.5
linha 2 coluna 1 -> 9.0
linha 2 coluna 2 -> 8.5
Média do participante A = 8.17
Média do participante B = 6.17
Média do participante C = 9.0
```

</details>

> 🤔 **Pergunta:** na média de cada pessoa, por que `soma = 0` está **dentro** do primeiro `for`, e não antes dele? (Compare com o erro comum do módulo 09.)

<details>
<summary>💡 <b>Resposta</b></summary>

Porque cada pessoa precisa de **uma soma nova**. Se `soma = 0` ficasse fora, a soma de B começaria com as notas de A. Aqui, "zerar dentro do laço externo" é exatamente o que queremos.

</details>

---

## ⌨️ Ler três números para uma lista · [06_ler_tres_numeros.py](06_ler_tres_numeros.py)

```python
valores = []

for i in range(3):
    valor = int(input("Digite o valor " + str(i + 1) + ": "))
    valores.append(valor)

print("Lista lida:", valores)
print("Soma:", sum(valores))
print("Maior:", max(valores))
```

```bash
python3 10-listas/06_ler_tres_numeros.py
```

<details>
<summary>👀 <b>Resultado esperado</b> (digitando 4, 10 e 7)</summary>

```text
Digite o valor 1: 4
Digite o valor 2: 10
Digite o valor 3: 7
Lista lida: [4, 10, 7]
Soma: 21
Maior: 10
```

</details>

> ✏️ **Mudança ao vivo:** volte ao `09-repeticao/06_contador_e_acumulador.py` e, além de somar, guarde cada tempo numa lista `tempos` com `append`. No fim, `print(tempos)`. Agora os valores **não somem mais**.

---

## ⚠️ Erros comuns

| Sintoma | Causa provável | Correção |
|---|---|---|
| `IndexError: list index out of range` | Pediu uma posição que não existe (lembre: o último índice é `len(lista) - 1`) | Confira o tamanho com `len()` |
| Pegou o elemento "vizinho" | Contou a partir de 1, não de 0 | Posição humana = índice + 1 |
| `AttributeError: ... has no attribute 'adicionar'` | Usou o nome do português estruturado | Em Python: `append` |
| A lista fica com um valor só | `lista = []` **dentro** do laço, recriando a lista a cada volta | Crie a lista **antes** do laço |

---

## 🎯 Qual é a saída?

<details>
<summary>🧩 <b>Desafio 1</b></summary>

```python
v = [3, 1, 4, 1, 5]
print(v[1] + v[-1])
```

Resposta: `6` (1 + 5).

</details>

<details>
<summary>🧩 <b>Desafio 2</b></summary>

```python
v = []
for i in range(4):
    v.append(i * 10)
print(len(v), v[2])
```

Resposta: `4 20`.

</details>

<details>
<summary>🧩 <b>Desafio 3</b></summary>

```python
m = [[1, 2], [3, 4], [5, 6]]
print(m[2][0], len(m), len(m[0]))
```

Resposta: `5 3 2` (linha 2, coluna 0; 3 linhas; 2 colunas).

</details>

---

<details>
<summary>📌 <b>Resumo em uma tela</b></summary>

- Lista: `[v1, v2, ...]`. Guarda vários valores **em ordem**; pode mudar.
- Índice começa em **0**; `-1` é o último; posição inexistente gera `IndexError`.
- `append(valor)` acrescenta no fim; `len(lista)` diz o tamanho.
- `for valor in lista:` percorre; com contador, acumulador e `if` você obtém média, contagem e maior valor.
- Lista de listas = tabela: `tabela[linha][coluna]` e **repetição aninhada**.

</details>

### ➡️ E agora?

Na lista de notas, o **nome** do participante e a **nota** ficaram em listas separadas (`nomes` e `notas`), ligados só pela posição. E se quisermos manter **nome e nota juntos**, num pacote que não se desfaz? É o papel da **tupla**.

> 🕵️ **No laboratório virtual (Caso Lago Feio):** este conteúdo aparece no **Capítulo 04 · Os primeiros registros**, com a história continuando de onde parou. [▶️ Abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/04_os_primeiros_registros.ipynb) · [📖 Ler o capítulo no GitHub](../colab/README.md#capítulo-04--os-primeiros-registros)

<div align="center">

[← 09 Repetição](../09-repeticao/README.md) · [🏠 Início](../README.md) · [🟩 Parte 2](../PARTE_2.md) · **[11 Tuplas →](../11-tuplas/README.md)**

</div>
