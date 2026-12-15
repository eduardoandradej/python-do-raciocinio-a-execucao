<div align="center">

[🏠 Início](../README.md) · [🟩 Parte 2](../PARTE_2.md) · [← 12 Dicionários](../12-dicionarios/README.md) · **13 Do português ao Python** · [🏋️ Exercícios da Parte 2 →](../exercicios/PARTE_2.md)

`🟩🟩🟩🟩🟩 Parte 2 · módulo 13 de 13`

</div>

# 13 · Do português estruturado ao Python

> **Objetivo:** traduzir com segurança um algoritmo escrito em **português estruturado** para **Python**, conhecer as armadilhas da tradução (tipos, `input()`, maiúsculas) e **ler mensagens de erro** sem medo.

> ℹ️ A notação em português estruturado usada aqui pode variar um pouco da usada em aula (por exemplo, `←` em vez de `=`, ou `fim-se`). O que importa é a **correspondência de ideias**.

---

## 🔤 Troca de palavras

O raciocínio é o mesmo; **muda o vocabulário** e a forma de marcar os blocos (dois-pontos e recuo).

![Tabela de correspondência entre português estruturado e Python](../assets/ilustracoes/portugues-para-python.svg)

<details>
<summary>📋 <b>Tabela completa (copiável)</b></summary>

| Ideia | Português estruturado | Python | Visto em |
|---|---|---|---|
| Mostrar | `escrever("Olá")` | `print("Olá")` | [02](../02-ambiente-de-execucao/README.md) |
| Ler do teclado | `nota = ler()` | `nota = float(input("Nota: "))` | [03](../03-variaveis-e-tipos/README.md) |
| Atribuir | `total ← 0` ou `total = 0` | `total = 0` | [03](../03-variaveis-e-tipos/README.md) |
| Decisão | `se cond então ... senão ... fim-se` | `if cond:` / `else:` | [05](../05-logica-e-condicionais/README.md) |
| Várias decisões | `senão se` | `elif` | [05](../05-logica-e-condicionais/README.md) |
| Lógicos | `e`, `ou`, `não` | `and`, `or`, `not` | [05](../05-logica-e-condicionais/README.md) |
| Repetir com condição | `enquanto cond faça ... fim-enquanto` | `while cond:` | [09](../09-repeticao/README.md) |
| Repetir N vezes | `para i em intervalo(1, 6) faça` | `for i in range(1, 6):` | [09](../09-repeticao/README.md) |
| Lista | `lista.adicionar(x)`, `tamanho(lista)` | `lista.append(x)`, `len(lista)` | [10](../10-listas/README.md) |
| Dicionário | `ficha["unidade"]` | `ficha["unidade"]` | [12](../12-dicionarios/README.md) |
| Verdadeiro / falso | `verdadeiro`, `falso` | `True`, `False` | [04](../04-operadores/README.md) |
| Fim de bloco | `fim-se`, `fim-enquanto` | **o recuo termina** | todos |

</details>

---

## ↔️ Lado a lado

### Média de duas notas · [01_media_duas_notas.py](01_media_duas_notas.py)

| Português estruturado | Python |
|---|---|
| `nota1 = ler()` | `nota1 = float(input("Nota 1: "))` |
| `nota2 = ler()` | `nota2 = float(input("Nota 2: "))` |
| `media = (nota1 + nota2) / 2` | `media = (nota1 + nota2) / 2` |
| `escrever("Média:", media)` | `print("Média:", media)` |
| `se media >= 7 então` | `if media >= 7:` |
| `    escrever("Aprovado")` | `    print("Aprovado")` |
| `senão` | `else:` |
| `    escrever("Em recuperação")` | `    print("Em recuperação")` |

```bash
python3 13-do-portugues-ao-python/01_media_duas_notas.py
```

<details>
<summary>👀 <b>Resultado esperado</b> (digitando 7.5 e 8)</summary>

```text
Nota 1: 7.5
Nota 2: 8
Média: 7.75
Aprovado
```

</details>

<details>
<summary>👀 <b>Resultado esperado</b> (digitando 6 e 6.5)</summary>

```text
Nota 1: 6
Nota 2: 6.5
Média: 6.25
Em recuperação
```

</details>

> ⚠️ Use **ponto** como separador decimal: `7.5`. Digitar `7,5` gera `ValueError` (veja [Lendo mensagens de erro](#-lendo-mensagens-de-erro)).

### As outras estruturas, lado a lado

<details>
<summary>🔁 <b>enquanto → while</b></summary>

| Português estruturado | Python |
|---|---|
| `contador = 1` | `contador = 1` |
| `enquanto contador <= 5 faça` | `while contador <= 5:` |
| `    escrever(contador)` | `    print(contador)` |
| `    contador = contador + 1` | `    contador = contador + 1` |
| `fim-enquanto` | *(o recuo termina)* |

Arquivo: [`09-repeticao/02_enquanto.py`](../09-repeticao/02_enquanto.py)

</details>

<details>
<summary>🔢 <b>para → for</b></summary>

| Português estruturado | Python |
|---|---|
| `para i em intervalo(1, 11) faça` | `for i in range(1, 11):` |
| `    escrever(7, "x", i, "=", 7 * i)` | `    print(7, "x", i, "=", 7 * i)` |
| `fim-para` | *(o recuo termina)* |

Arquivo: [`09-repeticao/08_tabuada.py`](../09-repeticao/08_tabuada.py)

</details>

<details>
<summary>🗄️ <b>listas</b></summary>

| Português estruturado | Python |
|---|---|
| `valores = []` | `valores = []` |
| `para i em intervalo(3) faça` | `for i in range(3):` |
| `    valores.adicionar(ler())` | `    valores.append(int(input("Valor: ")))` |
| `escrever(tamanho(valores))` | `print(len(valores))` |

Arquivo: [`10-listas/06_ler_tres_numeros.py`](../10-listas/06_ler_tres_numeros.py)

</details>

<details>
<summary>🗂️ <b>dicionários</b></summary>

| Português estruturado | Python |
|---|---|
| `contagem = {}` | `contagem = {}` |
| `para tipo em recebidos faça` | `for tipo in recebidos:` |
| `    se tipo em contagem então` | `    if tipo in contagem:` |
| `        contagem[tipo] = contagem[tipo] + 1` | `        contagem[tipo] = contagem[tipo] + 1` |
| `    senão` | `    else:` |
| `        contagem[tipo] = 1` | `        contagem[tipo] = 1` |

Arquivo: [`12-dicionarios/03_contar.py`](../12-dicionarios/03_contar.py)

</details>

---

## 🔍 Três armadilhas da tradução

### 1. `type()` e o `input()` que sempre devolve texto · [02_tipos_e_input.py](02_tipos_e_input.py)

No português estruturado, `ler()` costuma "adivinhar" o tipo. Em Python, **`input()` devolve sempre `str`**; quem converte é você (`int()`, `float()`).

```python
print(type(10), type(2.5), type("texto"), type(True))
print(type([1, 2]), type((1, 2)), type({"a": 1}))

valor = input("Digite um número: ")
print("Você digitou", valor, "e o tipo é", type(valor))    # sempre str!

numero = int(valor)
print("Depois de int():", numero, type(numero))
print("O dobro é", numero * 2)
print("Sem converter, valor * 2 daria", valor * 2)          # repete o texto
```

```bash
python3 13-do-portugues-ao-python/02_tipos_e_input.py
```

<details>
<summary>👀 <b>Resultado esperado</b> (digitando 21)</summary>

```text
<class 'int'> <class 'float'> <class 'str'> <class 'bool'>
<class 'list'> <class 'tuple'> <class 'dict'>
Digite um número: 21
Você digitou 21 e o tipo é <class 'str'>
Depois de int(): 21 <class 'int'>
O dobro é 42
Sem converter, valor * 2 daria 2121
```

</details>

> 🤔 **Pergunta:** por que `"21" * 2` dá `2121` e não um erro? Com texto, `*` significa **repetir** e `+` significa **juntar**: `"21" + "21"` também dá `2121`. O operador muda de sentido conforme o tipo.

### 2. Maiúsculas e minúsculas · [03_maiusculas.py](03_maiusculas.py)

Para o Python, `"Sim"`, `"sim"` e `"SIM"` são **textos diferentes**, e `Nota` e `nota` são **variáveis diferentes**. `True` e `False` exigem inicial maiúscula.

```python
resposta = "  Sim "                           # como alguém poderia digitar

print(resposta == "sim")                      # False
print(resposta.strip().lower() == "sim")      # True: tira espaços e põe em minúsculas

print("unidade alfa".upper())                 # UNIDADE ALFA
print("UNIDADE ALFA".lower())                 # unidade alfa
print("unidade alfa".title())                 # Unidade Alfa
```

```bash
python3 13-do-portugues-ao-python/03_maiusculas.py
```

<details>
<summary>👀 <b>Resultado esperado</b></summary>

```text
False
True
UNIDADE ALFA
unidade alfa
Unidade Alfa
```

</details>

### 3. O bloco é o recuo

No português estruturado, `fim-se` e `fim-enquanto` fecham o bloco. Em Python, **quem fecha o bloco é o recuo**. Uma linha a menos de recuo **sai** do bloco; isso muda o resultado sem gerar erro.

| Recuado: **dentro** do `for` (3 vezes) | Sem recuo: **depois** do `for` (1 vez) |
|---|---|
| `for i in range(3):`<br/>`    print("conferido")` | `for i in range(3):`<br/>`    total = i`<br/>`print("conferido")` |

---

## 🩺 Lendo mensagens de erro

Errar faz parte. A mensagem de erro (o **traceback**) é o Python dizendo **onde** e **o quê**. Leia **de baixo para cima**.

![Como ler uma mensagem de erro do Python](../assets/ilustracoes/anatomia-do-erro.svg)

1. **Última linha:** o **tipo** do erro e a mensagem. Comece sempre por ela.
2. **`File ..., line N`:** o arquivo e a **linha**. Abra no `nano` e vá até lá.
3. **A linha de código** e os `^` que apontam o trecho problemático.

> ℹ️ O desenho dos `^`/`~` e o caminho do arquivo variam conforme a versão do Python e a pasta onde o repositório foi clonado. **A última linha é a parte estável.**

### 🧪 Laboratório de erros: [`erros/`](erros/)

Cada arquivo de `erros/` tem **um erro de propósito**. O ciclo é: **prever** o tipo do erro, **executar**, **ler** a última linha e **corrigir** no `nano`.

```bash
python3 13-do-portugues-ao-python/erros/01_nameerror.py
```

<details>
<summary>👀 <b>Exemplo de saída</b> (Python 3.13; o caminho muda conforme a pasta)</summary>

```text
Traceback (most recent call last):
  File ".../13-do-portugues-ao-python/erros/01_nameerror.py", line 6, in <module>
    print(Total)
          ^^^^^
NameError: name 'Total' is not defined. Did you mean: 'total'?
```

</details>

| Arquivo | Código com erro | Última linha (o que ler) | Correção |
|---|---|---|---|
| [01_nameerror.py](erros/01_nameerror.py) | `print(Total)` | `NameError: name 'Total' is not defined` | `print(total)`: maiúscula importa |
| [02_syntaxerror.py](erros/02_syntaxerror.py) | `if pendencias > 0` | `SyntaxError: expected ':'` | `if pendencias > 0:` |
| [03_indentationerror.py](erros/03_indentationerror.py) | `print(i)` sem recuo após o `for` | `IndentationError: expected an indented block ...` | 4 espaços antes de `print` |
| [04_typeerror.py](erros/04_typeerror.py) | `"15" + 1` | `TypeError: can only concatenate str (not "int") to str` | `int(quantidade) + 1` |
| [05_valueerror.py](erros/05_valueerror.py) | `int("doze")` | `ValueError: invalid literal for int() with base 10: 'doze'` | digitar `12` (ou tratar com `try`/`except`) |
| [06_indexerror.py](erros/06_indexerror.py) | `unidades[3]` numa lista de 3 | `IndexError: list index out of range` | o último é `unidades[2]` ou `unidades[-1]` |
| [07_keyerror.py](erros/07_keyerror.py) | `registro["situacao"]` | `KeyError: 'situacao'` | `registro.get("situacao", "não informada")` |
| [08_zerodivisionerror.py](erros/08_zerodivisionerror.py) | `soma / quantidade` com `quantidade = 0` | `ZeroDivisionError: division by zero` | `if quantidade > 0:` antes de dividir |

> 💡 **SyntaxError e IndentationError** aparecem **antes** de qualquer linha ser executada (o Python não consegue nem "ler" o programa). Os outros acontecem **durante** a execução, na linha indicada.

> ✏️ **Mudança ao vivo:** corrija `erros/01_nameerror.py` no `nano`, execute de novo, veja `10` na tela e confira com `git diff`. Para desfazer: `git restore 13-do-portugues-ao-python/erros/01_nameerror.py`.

---

## 🎯 Qual é a linha em Python?

<details>
<summary>🧩 <b>Traduza cada linha</b> (clique para ver as respostas)</summary>

| Português estruturado | Python |
|---|---|
| `escrever("Total:", total)` | `print("Total:", total)` |
| `idade = ler()` *(número inteiro)* | `idade = int(input("Idade: "))` |
| `se pendencias = 0 então` | `if pendencias == 0:` ⚠️ comparação é `==` |
| `enquanto resposta <> "n" faça` | `while resposta != "n":` |
| `para i em intervalo(10) faça` | `for i in range(10):` |
| `notas.adicionar(8.5)` | `notas.append(8.5)` |
| `escrever(tamanho(notas))` | `print(len(notas))` |
| `se "unidade" em ficha então` | `if "unidade" in ficha:` |
| `se nota >= 7 e frequencia >= 75 então` | `if nota >= 7 and frequencia >= 75:` |

</details>

---

## ☁️ E o Colab?

Se a turma também usa **notebooks** (Google Colab ou Jupyter), **todo o código deste repositório funciona lá**: copie o conteúdo de um `.py` para uma célula e execute. Duas diferenças:

- No notebook, `input()` abre uma caixa de digitação **abaixo da célula**.
- No notebook, a última expressão da célula aparece sem `print()`; no terminal, **só aparece o que passa por `print()`**.

O terminal continua sendo o laboratório desta aula: ele mostra o ciclo completo **editar → executar → `git diff`**.

---

<details>
<summary>📌 <b>Resumo em uma tela</b></summary>

- Mesmo raciocínio, outro vocabulário: `escrever→print`, `ler→input`, `se→if`, `enquanto→while`, `para→for`, `adicionar→append`, `tamanho→len`.
- Em Python o bloco é **`:` + recuo**; não existe `fim-se`.
- `input()` devolve **texto**: converta com `int()`/`float()`; decimal com **ponto**.
- Maiúsculas importam: `Nota ≠ nota`, `True` e `False` com inicial maiúscula.
- Erro? Leia a **última linha**, depois o **número da linha**, corrija e execute de novo.

</details>

### ➡️ E agora?

Hora de praticar sozinho: os [🏋️ exercícios da Parte 2](../exercicios/PARTE_2.md) cobrem repetição, listas, tuplas e dicionários, com gabaritos executáveis.

<div align="center">

[← 12 Dicionários](../12-dicionarios/README.md) · [🏠 Início](../README.md) · [🟩 Parte 2](../PARTE_2.md) · **[🏋️ Exercícios da Parte 2 →](../exercicios/PARTE_2.md)**

</div>
