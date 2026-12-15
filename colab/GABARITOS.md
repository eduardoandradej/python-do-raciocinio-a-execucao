# 🔑 Gabaritos do laboratório virtual

[🧪 Laboratório virtual](README.md) · [🏠 Início](../README.md)

> Tente **antes** de consultar. As respostas também são verificadas automaticamente dentro de cada notebook. Dados fictícios.

## 00 · Boas-vindas

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/00_boas_vindas.ipynb)

- 🔮 **Previsão 1:** `6`

## 01 · Variáveis e operadores

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/01_variaveis_e_operadores.ipynb)

- 🔮 **Previsão 1:** `str`
- 🔮 **Previsão 2:** `2`

**🛠️ Construção 1.** 36 / 48 = 0,75; vezes 100 = 75,0.

```python
recebidas = 48
concluidas = 36
resultado = round(concluidas / recebidas * 100, 1)
print(resultado)
```


## 02 · Condicionais

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/02_condicionais.ipynb)

- 🔮 **Previsão 1:** `Prazo próximo do fim.`

**🛠️ Construção 1.** A ordem importa: primeiro o caso mais completo (laudo emitido).

```python
exame_realizado = True
laudo_emitido = False

if laudo_emitido:
    resultado = "concluída"
elif exame_realizado:
    resultado = "em andamento"
else:
    resultado = "aguardando"
print(resultado)
```


## 03 · Repetição

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/03_repeticao.ipynb)

- 🔮 **Previsão 1:** `6`
- 🔮 **Previsão 2:** `30`

**🛠️ Construção 1.** Acumulador começa em 0 antes do for e soma cada valor.

```python
horas = [2, 3, 1, 4, 2]
total = 0
for h in horas:
    total = total + h
resultado = total
print(resultado)
```


## 04 · Listas

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/04_listas.ipynb)

- 🔮 **Previsão 1:** `RO-102`
- 🔮 **Previsão 2:** `2`

**🛠️ Construção 1.** Contador soma 1 apenas quando a condição é verdadeira.

```python
situacoes = ["concluída", "pendente", "pendente", "concluída", "pendente", "em análise"]
contador = 0
for s in situacoes:
    if s == "pendente":
        contador = contador + 1
resultado = contador
print(resultado)
```


## 05 · Tuplas

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/05_tuplas.ipynb)

- 🔮 **Previsão 1:** `tupla`
- 🔮 **Previsão 2:** `qui`

**🛠️ Construção 1.** Mesmo algoritmo do maior, trocando > por <.

```python
fichas = [("seg", 34), ("ter", 41), ("qua", 29), ("qui", 47), ("sex", 38)]
menor_dia, menor = fichas[0]
for dia, qtd in fichas:
    if qtd < menor:
        menor_dia, menor = dia, qtd
resultado = menor_dia
print(resultado)
```


## 06 · Dicionários

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/06_dicionarios.ipynb)

- 🔮 **Previsão 1:** `bool`
- 🔮 **Previsão 2:** `4`

**🛠️ Construção 1.** Padrão de contagem: chave nova começa em 1; chave existente soma 1.

```python
exames = ["local", "documentoscopia", "local", "balística", "documentoscopia", "local"]
contagem = {}
for e in exames:
    if e in contagem:
        contagem[e] = contagem[e] + 1
    else:
        contagem[e] = 1
resultado = contagem
print(resultado)
```


## 07 · Estruturas combinadas

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/07_estruturas_combinadas.ipynb)

- 🔮 **Previsão 1:** `estelionato`

**🛠️ Construção 1.** Agrupar = somar o valor na chave da categoria.

```python
bens = [{"lacre": "L-01", "setor": "Depósito 1", "itens": 4},
        {"lacre": "L-02", "setor": "Depósito 2", "itens": 10},
        {"lacre": "L-03", "setor": "Depósito 1", "itens": 6}]
por_setor = {}
for bem in bens:
    por_setor[bem["setor"]] = por_setor.get(bem["setor"], 0) + bem["itens"]
resultado = por_setor
print(resultado)
```


## 08 · Do português ao Python

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/08_portugues_para_python.ipynb)

- 🔮 **Previsão 1:** `ValueError`

**🛠️ Construção 1.** Tradução linha a linha: para→for, em→in, se→if.

```python
notas = [8, 6.5, 9, 7, 10]
acima = 0
for nota in notas:
    if nota > 7:
        acima = acima + 1
resultado = acima
print(resultado)
```


## 09 · Aplicações policiais

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/09_aplicacoes_policiais.ipynb)

- 🔮 **Previsão 1:** `85.3`

**🛠️ Construção 1.** Média = soma / quantidade: 90 / 5 = 18,0.

```python
esperas = [12, 25, 8, 30, 15]
total = 0
for e in esperas:
    total = total + e
resultado = round(total / len(esperas), 1)
print(resultado)
```


## 10 · 24 horas de atividade policial

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/10_dinamica_integradora.ipynb)

- 🔮 **Previsão 1:** `7`
- 🔮 **Previsão 2:** `25.0`

---

Gabaritos do [Caso Rio Morto](caso-rio-morto/GABARITO.md) · Gabarito comentado da [prática integrada](pratica-integrada/README.md#etapa-10--desafio-integrador)
