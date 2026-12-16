# 🏋️ Exercícios da Parte 2: repetição, listas, tuplas, dicionários e funções

[🏠 Início](../README.md) · [← 14 Funções](../14-funcoes/README.md) · **Exercícios da Parte 2** · [Gabaritos](gabaritos/README.md#parte-2) · [Exercícios da Parte 1](README.md)

> **Preveja o resultado antes de executar.** Para os exercícios de repetição, faça o **teste de mesa** no papel.
> Crie seus arquivos numa pasta própria (`mkdir -p ~/meus-exercicios`) e edite com `nano`. Todos os dados são fictícios.
> Se o programa não parar, interrompa com **`Ctrl+C`** e confira a atualização da variável de controle.

| # | Tema | Nível | Módulo |
|---|---|---|---|
| P2-01 | Contar de 1 a 5 com `while` | 🟢 | [09](../09-repeticao/README.md) |
| P2-02 | Somar de 1 a 5 | 🟢 | [09](../09-repeticao/README.md) |
| P2-03 | Contagem regressiva até 0 | 🟢 | [09](../09-repeticao/README.md) |
| P2-04 | Somar até digitar 0 | 🟡 | [09](../09-repeticao/README.md) |
| P2-05 | Média de notas com sentinela | 🟡 | [09](../09-repeticao/README.md) |
| P2-06 | Tabuada com `for` | 🟢 | [09](../09-repeticao/README.md) |
| P2-07 | Soma de 1 a 100 | 🟢 | [09](../09-repeticao/README.md) |
| P2-08 | Múltiplos de 3 | 🟡 | [09](../09-repeticao/README.md) |
| P2-09 | Média de uma lista | 🟢 | [10](../10-listas/README.md) |
| P2-10 | Quantas notas são 7 ou mais | 🟢 | [10](../10-listas/README.md) |
| P2-11 | Maior e menor sem `max()` | 🟡 | [10](../10-listas/README.md) |
| P2-12 | Ler valores para uma lista | 🟡 | [10](../10-listas/README.md) |
| P2-13 | Média de cada equipe (lista de listas) | 🔴 | [10](../10-listas/README.md) |
| P2-14 | Desempacotar uma tupla | 🟢 | [11](../11-tuplas/README.md) |
| P2-15 | Menor tempo e de quem | 🟡 | [11](../11-tuplas/README.md) |
| P2-16 | Ficha com dicionário | 🟢 | [12](../12-dicionarios/README.md) |
| P2-17 | Contar situações | 🟡 | [12](../12-dicionarios/README.md) |
| P2-18 | Somar por material | 🟡 | [12](../12-dicionarios/README.md) |
| P2-19 | Traduzir do português estruturado | 🟡 | [13](../13-do-portugues-ao-python/README.md) |
| P2-20 | Corrigir quatro erros | 🔴 | [13](../13-do-portugues-ao-python/README.md) |
| P2-21 | Função que converte em minutos | 🟢 | [14](../14-funcoes/README.md) |
| P2-22 | Função com decisão: situação do prazo | 🟢 | [14](../14-funcoes/README.md) |
| P2-23 | Função com repetição: o maior valor | 🟡 | [14](../14-funcoes/README.md) |
| P2-24 | Função que devolve uma contagem | 🟡 | [14](../14-funcoes/README.md) |
| P2-25 | Corrigir duas funções | 🔴 | [14](../14-funcoes/README.md) |

---

## 🔁 Repetição (módulo 09)

### P2-01 · Contar de 1 a 5 com `while` 🟢
Escreva os números de 1 a 5, um por linha, usando `while`. Identifique no seu código o **início**, a **condição** e a **atualização**.

### P2-02 · Somar de 1 a 5 🟢
Com `while` e um **acumulador**, calcule 1 + 2 + 3 + 4 + 5 e mostre `Soma: 15`. Faça o teste de mesa com as colunas `numero` e `soma`.

### P2-03 · Contagem regressiva até 0 🟢
Mostre de 10 até **0** (inclusive) e, ao final, `Encerrado.`. Depois refaça com `for` e `range()`: qual deve ser o **fim** do `range` para o 0 aparecer?

### P2-04 · Somar até digitar 0 🟡
Leia números inteiros até a pessoa digitar `0` e mostre a soma. Teste com `5`, `10`, `0` (esperado: `Soma: 15`) e com `0` direto (esperado: `Soma: 0`).

### P2-05 · Média de notas com sentinela 🟡
Leia notas até a pessoa digitar `-1` e mostre **quantas** notas foram lidas e a **média** com duas casas. Se nenhuma nota for informada, mostre `Nenhuma nota informada.`.
Teste com `8`, `0`, `9.5`, `-1`.
> 🤔 Por que aqui a sentinela é `-1` e não `0`?

### P2-06 · Tabuada com `for` 🟢
Leia um número e mostre a tabuada dele de 1 a 10, no formato `9 x 1 = 9`.

### P2-07 · Soma de 1 a 100 🟢
Com `for` e `range()`, calcule a soma de 1 a 100. Qual é o argumento final do `range` e por quê?

### P2-08 · Múltiplos de 3 🟡
Mostre os múltiplos de 3 entre 1 e 30 e, ao final, **quantos** são. Use `%`. Bônus: obtenha a mesma lista com `range` e **passo**.

---

## 🗄️ Listas (módulo 10)

### P2-09 · Média de uma lista 🟢
Dada `tempos = [12, 18, 25, 9, 16]` (minutos fictícios), calcule a média **com um `for`** e confira com `sum()` e `len()`.

### P2-10 · Quantas notas são 7 ou mais 🟢
Dada `notas = [7.0, 4.5, 8.0, 6.9, 10.0, 7.5]`, conte quantas são **7 ou mais** e mostre `Notas 7 ou mais: X de Y`.

### P2-11 · Maior e menor sem `max()` 🟡
Dada `variacoes = [-3, -8, -1, -5]`, encontre o maior e o menor valor **sem** `max()` e `min()`.
> 🤔 Teste começando com `maior = 0`. O que dá errado? Qual é a forma segura de começar?

### P2-12 · Ler valores para uma lista 🟡
Pergunte **quantos** valores serão digitados, leia-os para uma lista com `append`, mostre a lista, o tamanho e depois os valores **do último para o primeiro** (um por linha).

### P2-13 · Média de cada equipe (lista de listas) 🔴
Horas de capacitação fictícias de três equipes em quatro semanas:

```python
nomes = ["Equipe 1", "Equipe 2", "Equipe 3"]
horas = [
    [4, 6, 5, 7],
    [8, 8, 6, 2],
    [3, 5, 4, 4],
]
```

Mostre a média de **cada** equipe e a **média geral** (de todos os 12 valores, com duas casas). Qual é o valor de `horas[1][3]`?

---

## 📇 Tuplas (módulo 11)

### P2-14 · Desempacotar uma tupla 🟢
Dada `viatura = ("VT-07", 2019, 84500)` (prefixo, ano e quilometragem fictícios), desempacote em três variáveis e mostre cada uma. Bônus: com revisão a cada 10000 km, calcule a quilometragem da próxima revisão usando `//`.

### P2-15 · Menor tempo e de quem 🟡
Dada a lista de tuplas abaixo, encontre o **menor** tempo e **de qual equipe** ele é:

```python
atendimentos = [("Equipe 1", 22), ("Equipe 2", 15), ("Equipe 3", 31), ("Equipe 4", 18)]
```

---

## 🗂️ Dicionários (módulo 12)

### P2-16 · Ficha com dicionário 🟢
Crie `ficha = {"curso": "Capacitação Básica", "vagas": 30, "inscritos": 27}`. Mostre as vagas restantes; altere `inscritos` para 30; inclua `"situacao": "lotado"`; mostre a ficha; pergunte com `in` se existe a chave `"local"`; e leia `"local"` com `get`, usando `"a definir"` como padrão.

### P2-17 · Contar situações 🟡
Conte quantas vezes aparece cada situação e mostre uma por linha (`aberto -> 4`):

```python
situacoes = ["aberto", "concluído", "aberto", "em análise", "concluído", "aberto", "aberto"]
```

### P2-18 · Somar por material 🟡
Some as quantidades de cada material e informe qual material teve **mais** unidades:

```python
entradas = [("papel A4", 10), ("toner", 2), ("papel A4", 5), ("caneta", 50), ("toner", 1)]
```

---

## 🔤 Do português estruturado ao Python (módulo 13)

### P2-19 · Traduzir do português estruturado 🟡
Traduza para Python e teste com `4`, `8`, `6`, `10`, `0`:

```text
horas = []
total = 0
valor = inteiro(leia())
enquanto valor != 0:
    horas.adicionar(valor)
    total = total + valor
    valor = inteiro(leia())
se tamanho(horas) > 0:
    media = total / tamanho(horas)
    acima = 0
    para h em horas:
        se h > media:
            acima = acima + 1
    escreva("Média:", media)
    escreva("Acima da média:", acima)
senão:
    escreva("Nada informado.")
```

### P2-20 · Corrigir quatro erros 🔴
O programa abaixo tem **quatro erros**. Salve-o num arquivo, execute, **leia a última linha** da mensagem, corrija **um erro por vez** e execute de novo, até funcionar. Anote o tipo de cada erro.

```text
lista = []
total = 0
valores = [8, 12, 10]
for i in range(3)
    valor = valores[i]
    lista.adicionar(valor)
    Total = Total + valor
print("Lista:", lista)
print("Média:", total / len(Lista))
```

> 💡 Repare que o Python só mostra **um erro de cada vez**: depois de corrigir um, o próximo aparece.

---

## 🧩 Funções (módulo 14)

> Em cada exercício, termine com **testes `assert`** usando valores que você já sabe a resposta, incluindo o caso **no limite**.

### P2-21 · Função que converte em minutos 🟢
Crie `em_minutos(horas, minutos)` que **devolve** (com `return`) o total em minutos. Mostre `em_minutos(1, 30)` e o intervalo entre 06:10 e 07:40 usando a função duas vezes. Teste: `assert em_minutos(1, 30) == 90`.

### P2-22 · Função com decisão: situação do prazo 🟢
Crie `situacao_prazo(dias_decorridos, prazo)` que devolve `"no prazo"` ou `"vencido"`. O último dia (`dias_decorridos == prazo`) ainda está no prazo. Escreva três `assert`: antes, **exatamente no** e depois do limite.

### P2-23 · Função com repetição: o maior valor 🟡
Crie `maior(numeros)` **sem usar `max()`**. Teste com `[42, 35, 58, 27]` e com `[-5, -1, -8]`. Por que o resultado inicial não pode ser `0`?

### P2-24 · Função que devolve uma contagem 🟡
Crie `contar(itens)` que **devolve um dicionário** item → quantidade (módulo 12). Use com a lista abaixo e mostre um item por linha. Teste também `contar([]) == {}`.

```python
situacoes = ["aberto", "concluído", "aberto", "em análise", "aberto"]
```

### P2-25 · Corrigir duas funções 🔴
O programa abaixo tem **dois erros de função**. Execute, observe a saída e a última linha do erro, corrija **um por vez** e confirme com os `assert` do final. Resultado correto: `Soma: 28`, `Média: 7.0`, `Média + 1: 8.0`.

```python
def soma(numeros):
    total = 0
    for numero in numeros:
        total = total + numero
        return total

def media(numeros):
    print(soma(numeros) / len(numeros))

horas = [4, 8, 6, 10]
print("Soma:", soma(horas))
print("Média:", media(horas))
print("Média + 1:", media(horas) + 1)

assert soma(horas) == 28
assert media(horas) == 7.0
print("Testes ok.")
```

> 💡 Um dos erros **não** gera mensagem: a soma sai errada em silêncio. É para isso que servem os testes.

---

[🏠 Início](../README.md) · [✅ Gabaritos da Parte 2](gabaritos/README.md#parte-2) · [🏋️ Exercícios da Parte 1](README.md)
