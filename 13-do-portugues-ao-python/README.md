<div align="center">

[🏠 Início](../README.md) · [🟩 Parte 2](../PARTE_2.md) · [← 12 Dicionários](../12-dicionarios/README.md) · **13 Do português ao Python** · [14 Funções →](../14-funcoes/README.md) · [🕵️ Colab: cap. 08](../colab/README.md#capítulo-08--revisando-os-registros)

`🟩🟩🟩🟩🟩⬜ Parte 2 · módulo 13 de 14`

</div>

# 13 · Do português estruturado ao Python

> **Objetivo:** traduzir com segurança um algoritmo escrito em **português estruturado** para **Python**, conhecer as armadilhas da tradução (tipos, `input()`, maiúsculas) e **ler mensagens de erro** sem medo.

> ℹ️ A notação em português estruturado segue a **tabela de troca de palavras** usada em aula (`escreva`, `leia`, `se`/`senão se`/`senão`, `para … em intervalo(…):`). Outras apostilas usam variações, como `←` ou `fim-se`; o que importa é a **correspondência de ideias**.

---

## 🔤 Troca de palavras

O raciocínio é o mesmo e **só muda o vocabulário**. Colchetes, parênteses, chaves, operadores, dois-pontos e recuo são **os mesmos** nas duas notações.

![A troca de palavras: do português estruturado ao Python](../assets/ilustracoes/portugues-para-python.svg)

<details>
<summary>📋 <b>Tabela completa (copiável)</b></summary>

| Grupo | Português estruturado | Python | Visto em |
|---|---|---|---|
| Entrada e saída | `escreva(...)` | `print(...)` | [02](../02-ambiente-de-execucao/README.md) |
| Entrada e saída | `leia()` | `input()` | [03](../03-variaveis-e-tipos/README.md) |
| Tipos e valores | `inteiro(x)`, `real(x)`, `texto(x)`, `tipo(x)` | `int(x)`, `float(x)`, `str(x)`, `type(x)` | [03](../03-variaveis-e-tipos/README.md) |
| Tipos e valores | `Verdadeiro`, `Falso` | `True`, `False` | [03](../03-variaveis-e-tipos/README.md) |
| Lógica e decisão | `e`, `ou`, `não` | `and`, `or`, `not` | [05](../05-logica-e-condicionais/README.md) |
| Lógica e decisão | `se`, `senão se`, `senão` | `if`, `elif`, `else` | [05](../05-logica-e-condicionais/README.md) |
| Repetição | `enquanto` | `while` | [09](../09-repeticao/README.md) |
| Repetição | `para i em intervalo(1, 6):` | `for i in range(1, 6):` | [09](../09-repeticao/README.md) |
| Listas | `tamanho(notas)`, `notas.adicionar(8)` | `len(notas)`, `notas.append(8)` | [10](../10-listas/README.md) |
| Listas | `para nota em notas:` | `for nota in notas:` | [10](../10-listas/README.md) |
| Dicionários | `"Participante A" em notas` | `"Participante A" in notas` | [12](../12-dicionarios/README.md) |
| Dicionários | `para nome, nota em notas.itens():` | `for nome, nota in notas.items():` | [12](../12-dicionarios/README.md) |
| Iguais nos dois | `[ ]`, `( )`, `{ }`, operadores, dois-pontos, recuo | os mesmos | todos |

</details>

---

## ↔️ Lado a lado

### Média de duas notas · [01_media_duas_notas.py](01_media_duas_notas.py)

![Lado a lado: o mesmo algoritmo nas duas notações](../assets/ilustracoes/lado-a-lado-media.svg)

| Português estruturado | Python |
|---|---|
| `nota1 = real(leia())` | `nota1 = float(input("Nota 1: "))` |
| `nota2 = real(leia())` | `nota2 = float(input("Nota 2: "))` |
| `media = (nota1 + nota2) / 2` | `media = (nota1 + nota2) / 2` |
| `escreva("Média:", media)` | `print("Média:", media)` |
| `se media >= 7:` | `if media >= 7:` |
| `    escreva("Aprovado")` | `    print("Aprovado")` |
| `senão:` | `else:` |
| `    escreva("Em recuperação")` | `    print("Em recuperação")` |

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
| `enquanto contador <= 5:` | `while contador <= 5:` |
| `    escreva(contador)` | `    print(contador)` |
| `    contador = contador + 1` | `    contador = contador + 1` |

Arquivo: [`09-repeticao/02_enquanto.py`](../09-repeticao/02_enquanto.py)

</details>

<details>
<summary>🔢 <b>para → for</b></summary>

| Português estruturado | Python |
|---|---|
| `para i em intervalo(1, 11):` | `for i in range(1, 11):` |
| `    escreva(7, "x", i, "=", 7 * i)` | `    print(7, "x", i, "=", 7 * i)` |

Arquivo: [`09-repeticao/08_tabuada.py`](../09-repeticao/08_tabuada.py)

</details>

<details>
<summary>🗄️ <b>listas</b></summary>

| Português estruturado | Python |
|---|---|
| `valores = []` | `valores = []` |
| `para i em intervalo(3):` | `for i in range(3):` |
| `    valores.adicionar(inteiro(leia()))` | `    valores.append(int(input("Valor: ")))` |
| `escreva(tamanho(valores))` | `print(len(valores))` |

Arquivo: [`10-listas/06_ler_tres_numeros.py`](../10-listas/06_ler_tres_numeros.py)

</details>

<details>
<summary>🗂️ <b>dicionários</b></summary>

| Português estruturado | Python |
|---|---|
| `contagem = {}` | `contagem = {}` |
| `para tipo em recebidos:` | `for tipo in recebidos:` |
| `    se tipo em contagem:` | `    if tipo in contagem:` |
| `        contagem[tipo] = contagem[tipo] + 1` | `        contagem[tipo] = contagem[tipo] + 1` |
| `    senão:` | `    else:` |
| `        contagem[tipo] = 1` | `        contagem[tipo] = 1` |

Arquivo: [`12-dicionarios/03_contar.py`](../12-dicionarios/03_contar.py)

</details>

---

## 🔍 Três armadilhas da tradução

### 1. `type()` e o `input()` que sempre devolve texto · [02_tipos_e_input.py](02_tipos_e_input.py)

Na tabela, `leia()` vira `input()` e a conversão é um passo **separado** nos dois lados: `real(leia())` vira `float(input())`, `inteiro(leia())` vira `int(input())`. Em Python, **`input()` devolve sempre `str`**; sem converter, o número digitado continua sendo texto.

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

Na notação da aula, o bloco já é marcado por **dois-pontos e recuo**, como em Python (não há `fim-se`). A diferença é que, em Python, o recuo é **obrigatório e exato**: uma linha a menos de recuo **sai** do bloco, o que muda o resultado sem gerar erro; um recuo faltando gera `IndentationError`.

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
| `escreva("Total:", total)` | `print("Total:", total)` |
| `idade = inteiro(leia())` | `idade = int(input("Idade: "))` |
| `x = texto(10)` | `x = str(10)` |
| `se pendencias == 0:` | `if pendencias == 0:` |
| `senão se pendencias <= 5:` | `elif pendencias <= 5:` |
| `enquanto resposta != "n":` | `while resposta != "n":` |
| `para i em intervalo(10):` | `for i in range(10):` |
| `notas.adicionar(8.5)` | `notas.append(8.5)` |
| `escreva(tamanho(notas))` | `print(len(notas))` |
| `se "unidade" em ficha:` | `if "unidade" in ficha:` |
| `se nota >= 7 e frequencia >= 75:` | `if nota >= 7 and frequencia >= 75:` |
| `para nome, nota em notas.itens():` | `for nome, nota in notas.items():` |
| `escreva(Verdadeiro e não Falso)` | `print(True and not False)` |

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
- Colchetes, parênteses, chaves, operadores, dois-pontos e recuo são **os mesmos**; em Python o recuo é obrigatório.
- `input()` devolve **texto**: converta com `int()`/`float()`; decimal com **ponto**.
- Maiúsculas importam: `Nota ≠ nota`, `True` e `False` com inicial maiúscula.
- Erro? Leia a **última linha**, depois o **número da linha**, corrija e execute de novo.

</details>

### ➡️ E agora?

Falta um passo: dar **nome** a cada passo do algoritmo. No [módulo 14](../14-funcoes/README.md) você cria as próprias **funções**, devolve resultados com `return` e as testa com `assert`. Depois, os [🏋️ exercícios da Parte 2](../exercicios/PARTE_2.md) cobrem tudo, com gabaritos executáveis.

> 🕵️ **No laboratório virtual (Caso Lago Feio):** este conteúdo aparece no **Capítulo 08 · Revisando os registros**, com a história continuando de onde parou. [▶️ Abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/08_revisando_os_registros.ipynb) · [📖 Ler o capítulo no GitHub](../colab/README.md#capítulo-08--revisando-os-registros)

<div align="center">

[← 12 Dicionários](../12-dicionarios/README.md) · [🏠 Início](../README.md) · [🟩 Parte 2](../PARTE_2.md) · **[14 Funções →](../14-funcoes/README.md)**

</div>
