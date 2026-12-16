<div align="center">

[🏠 Início](../README.md) · [🟩 Parte 2](../PARTE_2.md) · [← 08 Próximos passos](../08-proximos-passos/README.md) · **09 Repetição** · [10 Listas →](../10-listas/README.md) · [🕵️ Colab: cap. 03](../colab/README.md#capítulo-03--o-atendimento-ao-local)

`🟩⬜⬜⬜⬜⬜ Parte 2 · módulo 09 de 14` · ⭐ **núcleo da Parte 2**

</div>

# 09 · Repetição: `while` e `for`

> **Objetivo:** fazer o computador repetir um bloco de instruções **sem copiar e colar código**, controlando **quando começa, quando para e o que muda a cada volta**.
> **Mundo real → português estruturado → Python → execução → teste de mesa.**

<details>
<summary>🧭 <b>Onde estamos</b> (clique para abrir)</summary>

Na Parte 1 o programa andava **em linha reta**, e o `if` (módulo 05) criou **bifurcações**. Agora o caminho ganha uma **volta**: o programa pode retornar a um ponto e executar de novo.

```mermaid
flowchart LR
    A["Parte 1<br/>sequência<br/>e decisão"] --> B["09<br/>repetição"]:::agora --> C["10<br/>listas"] --> D["11<br/>tuplas"] --> E["12<br/>dicionários"] --> F["13<br/>português<br/>→ Python"] --> G["14<br/>funções"]
    classDef agora fill:#F2B705,stroke:#0F2A4A,color:#0F172A
```

</details>

---

## 🏠 Você já repete procedimentos

![Repetição como conferência de uma pilha de documentos](../assets/ilustracoes/repeticao-conferencia.svg)

Conferir uma pilha de documentos é um algoritmo com **repetição**: *enquanto* houver documento, pegue, confira, separe. Ninguém escreve "confira o documento 1, confira o documento 2…" até o 300. Escreve-se a regra **uma vez**, mais a **condição de parada**.

### Por que repetir? Primeiro, sem repetição · [01_sem_repeticao.py](01_sem_repeticao.py)

```python
print(1)
print(2)
print(3)
print(4)
print(5)
```

```bash
python3 09-repeticao/01_sem_repeticao.py
```

> 🤔 **Pergunta:** e se fosse de 1 a 1000? Quantas linhas você escreveria? E se o limite só fosse conhecido durante a execução?

---

## 🔁 `enquanto` / `while`

![Anatomia do while: início, condição e atualização](../assets/ilustracoes/anatomia-do-while.svg)

| Português estruturado | Python |
|---|---|
| `contador = 1` | `contador = 1` |
| `enquanto contador <= 5:` | `while contador <= 5:` |
| `    escreva(contador)` | `    print(contador)` |
| `    contador = contador + 1` | `    contador = contador + 1` |

```mermaid
flowchart TD
    A([início]) --> B["contador = 1"]
    B --> C{"contador <= 5 ?"}
    C -->|True| D["print(contador)"]
    D --> E["contador = contador + 1"]
    E --> C
    C -->|False| F["print('Fim...')"]
    F --> G([fim])
```

> 💡 A diferença para o `if`: no `if` o bloco executa **no máximo uma vez**. No `while`, ao terminar o bloco **o programa volta e pergunta de novo**.

### ▶️ Executar · [02_enquanto.py](02_enquanto.py)

```python
contador = 1                      # 1. início

while contador <= 5:              # 2. condição
    print(contador)
    contador = contador + 1       # 3. atualização

print("Fim. O contador terminou valendo", contador)
```

> 🔮 **Antes de executar, preveja:** quantos números aparecem? Com que valor o contador termina?

```bash
python3 09-repeticao/02_enquanto.py
```

<details>
<summary>👀 <b>Resultado esperado</b></summary>

```text
1
2
3
4
5
Fim. O contador terminou valendo 6
```

O contador termina em **6**, não em 5: é o valor de `6 <= 5` (falso) que faz o laço parar.

</details>

> ✏️ **Mudança ao vivo:** troque `<= 5` por `< 5` e execute de novo. Quantos números aparecem agora? Depois troque para `<= 10`.

### Contagem regressiva · [03_contagem_regressiva.py](03_contagem_regressiva.py)

Mesma estrutura, outro sentido: começa alto, a condição vira `>= 1` e a atualização **subtrai**.

```python
segundos = 5

while segundos >= 1:
    print(segundos)
    segundos = segundos - 1

print("Início do treinamento!")
```

```bash
python3 09-repeticao/03_contagem_regressiva.py
```

<details>
<summary>👀 <b>Resultado esperado</b></summary>

```text
5
4
3
2
1
Início do treinamento!
```

</details>

---

## ➕ Contador e acumulador

![Contador soma 1; acumulador soma o valor da vez](../assets/ilustracoes/contador-e-acumulador.svg)

| | Pergunta que responde | Forma | Começa em |
|---|---|---|---|
| **Contador** | *Quantas vezes?* | `contador = contador + 1` | `0` |
| **Acumulador** | *Quanto ao todo?* | `soma = soma + valor` | `0` |

### ▶️ Somar de 1 a 5 · [04_acumulador.py](04_acumulador.py)

```python
numero = 1
soma = 0

while numero <= 5:
    soma = soma + numero
    print("numero =", numero, "| soma =", soma)    # teste de mesa impresso pelo próprio programa
    numero = numero + 1

print("Soma de 1 a 5:", soma)
```

```bash
python3 09-repeticao/04_acumulador.py
```

<details>
<summary>👀 <b>Resultado esperado</b></summary>

```text
numero = 1 | soma = 1
numero = 2 | soma = 3
numero = 3 | soma = 6
numero = 4 | soma = 10
numero = 5 | soma = 15
Soma de 1 a 5: 15
```

</details>

### 📝 Teste de mesa: executar no papel

Antes de confiar no computador, **simule**: uma coluna por variável, uma linha por volta. Em dupla, uma pessoa lê o código em voz alta e a outra anota.

![Teste de mesa do programa que soma de 1 a 5](../assets/diagramas/teste-de-mesa.svg)

> 🤔 **Pergunta:** o que aconteceria se `soma = 0` estivesse **dentro** do `while`? Faça o teste de mesa e confira executando.

<details>
<summary>💡 <b>Resposta</b></summary>

A soma seria "zerada" a cada volta, e o programa terminaria com `Soma de 1 a 5: 5` (só o último número). **Onde** a linha fica (antes ou dentro do laço) muda o resultado.

</details>

---

## 🛑 Repetir até digitar 0 (sentinela)

Quando **não sabemos quantas vezes** vamos repetir, combinamos um valor que significa "parar": a **sentinela**.

| Português estruturado | Python |
|---|---|
| `total = 0` | `total = 0` |
| `quantidade = inteiro(leia())` | `quantidade = int(input("..."))` |
| `enquanto quantidade != 0:` | `while quantidade != 0:` |
| `    total = total + quantidade` | `    total = total + quantidade` |
| `    quantidade = inteiro(leia())` | `    quantidade = int(input("..."))` |
| `escreva(total)` | `print("Total...", total)` |

### ▶️ Executar · [05_repetir_ate_zero.py](05_repetir_ate_zero.py)

```python
total = 0
quantidade = int(input("Itens do lote (0 para encerrar): "))

while quantidade != 0:
    total = total + quantidade
    quantidade = int(input("Itens do lote (0 para encerrar): "))

print("Total de itens recebidos:", total)
```

```bash
python3 09-repeticao/05_repetir_ate_zero.py
```

<details>
<summary>👀 <b>Resultado esperado</b> (digitando 12, 8, 20 e 0)</summary>

```text
Itens do lote (0 para encerrar): 12
Itens do lote (0 para encerrar): 8
Itens do lote (0 para encerrar): 20
Itens do lote (0 para encerrar): 0
Total de itens recebidos: 40
```

</details>

> 🤔 **Pergunta:** por que o `input` aparece **duas vezes**, uma antes do `while` e outra no fim do bloco? O que aconteceria sem a segunda?

<details>
<summary>💡 <b>Resposta</b></summary>

O primeiro `input` dá o valor inicial para a condição. O segundo é a **atualização**: sem ele, `quantidade` nunca muda e a repetição não termina.

</details>

### ▶️ Contador + acumulador = média · [06_contador_e_acumulador.py](06_contador_e_acumulador.py)

```python
quantidade = 0          # contador
soma_minutos = 0        # acumulador

minutos = int(input("Minutos do atendimento (0 para encerrar): "))
while minutos != 0:
    quantidade = quantidade + 1
    soma_minutos = soma_minutos + minutos
    minutos = int(input("Minutos do atendimento (0 para encerrar): "))

if quantidade > 0:
    print("Atendimentos:", quantidade)
    print("Tempo médio:", round(soma_minutos / quantidade, 1), "min")
else:
    print("Nenhum atendimento informado.")    # evita dividir por zero
```

```bash
python3 09-repeticao/06_contador_e_acumulador.py
```

<details>
<summary>👀 <b>Resultado esperado</b> (digitando 15, 30, 20 e 0)</summary>

```text
Minutos do atendimento (0 para encerrar): 15
Minutos do atendimento (0 para encerrar): 30
Minutos do atendimento (0 para encerrar): 20
Minutos do atendimento (0 para encerrar): 0
Atendimentos: 3
Tempo médio: 21.7 min
```

</details>

> ✏️ **Mudança ao vivo:** execute de novo e digite **0 logo de cara**. Por que o `if quantidade > 0` é necessário? (Dica: módulo 13, [`ZeroDivisionError`](../13-do-portugues-ao-python/README.md#-lendo-mensagens-de-erro).)

---

## 🔢 `para ... em intervalo()` / `for ... in range()`

Quando **sabemos quantas voltas** queremos, o `for` é mais curto: ele cuida sozinho do **início**, da **condição** e da **atualização**.

![range(1, 6) gera 1, 2, 3, 4, 5: o fim não entra](../assets/ilustracoes/intervalo-range.svg)

| Português estruturado | Python |
|---|---|
| `para numero em intervalo(1, 6):` | `for numero in range(1, 6):` |
| `    escreva(numero)` | `    print(numero)` |

| `while` (3 linhas de controle) | `for` (1 linha) |
|---|---|
| `numero = 1`<br/>`while numero <= 5:`<br/>`    print(numero)`<br/>`    numero = numero + 1` | `for numero in range(1, 6):`<br/>`    print(numero)` |

### ▶️ Executar · [07_para_intervalo.py](07_para_intervalo.py)

```python
for numero in range(1, 6):
    print(numero)

print("---")
print(list(range(1, 6)))       # [1, 2, 3, 4, 5]   -> o 6 não entra
print(list(range(5)))          # [0, 1, 2, 3, 4]   -> começa em 0 se o início for omitido
print(list(range(0, 11, 2)))   # [0, 2, 4, 6, 8, 10] -> o terceiro número é o passo
print(list(range(5, 0, -1)))   # [5, 4, 3, 2, 1]   -> passo negativo: regressiva
```

```bash
python3 09-repeticao/07_para_intervalo.py
```

<details>
<summary>👀 <b>Resultado esperado</b></summary>

```text
1
2
3
4
5
---
[1, 2, 3, 4, 5]
[0, 1, 2, 3, 4]
[0, 2, 4, 6, 8, 10]
[5, 4, 3, 2, 1]
```

</details>

### Tabuada · [08_tabuada.py](08_tabuada.py)

```python
numero = 7

for i in range(1, 11):
    print(numero, "x", i, "=", numero * i)
```

```bash
python3 09-repeticao/08_tabuada.py
```

<details>
<summary>👀 <b>Resultado esperado</b></summary>

```text
7 x 1 = 7
7 x 2 = 14
7 x 3 = 21
7 x 4 = 28
7 x 5 = 35
7 x 6 = 42
7 x 7 = 49
7 x 8 = 56
7 x 9 = 63
7 x 10 = 70
```

</details>

> ✏️ **Mudança ao vivo:** troque o `7` por `int(input("Tabuada de: "))`. Agora o mesmo programa serve para qualquer número.

### Repetição com decisão: contar os pares · [09_contar_pares.py](09_contar_pares.py)

O `if` do módulo 05 pode morar **dentro** do laço. O operador `%` (resto da divisão) diz se o número é par.

```python
pares = 0                       # contador

for numero in range(1, 21):
    if numero % 2 == 0:
        pares = pares + 1

print("Pares de 1 a 20:", pares)

# Somar de 1 a 100 com for + acumulador:
soma = 0
for numero in range(1, 101):
    soma = soma + numero
print("Soma de 1 a 100:", soma)
```

```bash
python3 09-repeticao/09_contar_pares.py
```

<details>
<summary>👀 <b>Resultado esperado</b></summary>

```text
Pares de 1 a 20: 10
Soma de 1 a 100: 5050
```

</details>

> ✏️ **Mudança ao vivo:** conte os **múltiplos de 3** de 1 a 20. Só uma coisa muda no primeiro bloco. Qual? (Resposta: `% 2` vira `% 3`; o resultado é 6.)

---

## 🚫 Repetição que não executa nenhuma vez · [10_nenhuma_vez.py](10_nenhuma_vez.py)

O `while` testa a condição **antes** da primeira volta. Se ela já começa falsa, o bloco é pulado.

```python
contador = 10

while contador <= 5:
    print("Esta linha nunca aparece.")
    contador = contador + 1

print("O laço terminou sem nenhuma volta. contador =", contador)

# E o for com um intervalo vazio também não executa:
for i in range(5, 1):
    print("Nem esta.")
print("range(5, 1) está vazio:", list(range(5, 1)))
```

```bash
python3 09-repeticao/10_nenhuma_vez.py
```

<details>
<summary>👀 <b>Resultado esperado</b></summary>

```text
O laço terminou sem nenhuma volta. contador = 10
range(5, 1) está vazio: []
```

</details>

---

## ⚠️ Erros comuns

| Sintoma | Causa provável | Correção |
|---|---|---|
| O terminal não para de imprimir | **Repetição sem fim:** faltou a atualização (`contador = contador + 1`) ou ela vai no sentido errado | Pressione **`Ctrl+C`** para interromper e confira as 3 partes |
| Faltou ou sobrou uma volta | Confusão entre `<` e `<=`, ou esquecer que em `range(1, 5)` **o 5 não entra** | Faça o teste de mesa da última volta |
| A soma sai errada | Acumulador iniciado **dentro** do laço | `soma = 0` vai **antes** do laço |
| `IndentationError` ou só uma linha repete | Recuo errado: só repete o que está **recuado** abaixo do `while`/`for` | 4 espaços em todas as linhas do bloco |
| `SyntaxError: expected ':'` | Faltaram os dois-pontos no fim do `while`/`for` | `while condicao:` |

> 🧪 **Experimente com segurança:** apague a linha `contador = contador + 1` de `02_enquanto.py`, execute e veja o `1` se repetir. Interrompa com **`Ctrl+C`** e desfaça com `git restore 09-repeticao/02_enquanto.py` (ou `git diff` para conferir antes).

---

## 🎯 Desafios rápidos

<details>
<summary>🔢 <b>Quantas voltas?</b></summary>

| Código | Voltas |
|---|---|
| `for i in range(10):` | 10 (de 0 a 9) |
| `for i in range(1, 10):` | 9 |
| `for i in range(0, 10, 3):` | 4 (0, 3, 6, 9) |
| `i = 1` / `while i < 100: i = i * 2` | 7 (1, 2, 4, 8, 16, 32, 64) |
| `i = 5` / `while i > 5: ...` | 0 |

</details>

<details>
<summary>🧩 <b>Qual é a saída?</b></summary>

```python
total = 0
for n in range(1, 4):
    total = total + n * 2
print(total)
```

Resposta: `12` (2 + 4 + 6). Faça o teste de mesa com as colunas `n` e `total`.

</details>

---

<details>
<summary>📌 <b>Resumo em uma tela</b></summary>

- `while condição:` repete **enquanto** a condição for verdadeira; use quando **não sabe** quantas voltas (ex.: até digitar 0).
- `for variavel in range(início, fim):` repete um número **conhecido** de vezes; **o fim não entra**.
- Variável de controle: **início**, **condição**, **atualização**. Sem atualização, a repetição não termina (`Ctrl+C`).
- **Contador** soma 1; **acumulador** soma o valor; juntos dão a **média** (cuidado com divisão por zero).
- **Teste de mesa:** simular no papel, volta a volta, antes de executar.

</details>

### ➡️ E agora?

Somamos e contamos valores, mas **cada valor sumiu** depois de usado: ao final do `06_contador_e_acumulador.py`, não sabemos mais quais foram os tempos digitados. Para **guardar vários valores**, precisamos de uma **lista**.

> 🕵️ **No laboratório virtual (Caso Lago Feio):** este conteúdo aparece no **Capítulo 03 · O atendimento ao local**, com a história continuando de onde parou. [▶️ Abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/03_o_atendimento_ao_local.ipynb) · [📖 Ler o capítulo no GitHub](../colab/README.md#capítulo-03--o-atendimento-ao-local)

<div align="center">

[← 08 Próximos passos](../08-proximos-passos/README.md) · [🏠 Início](../README.md) · [🟩 Parte 2](../PARTE_2.md) · **[10 Listas →](../10-listas/README.md)**

</div>
