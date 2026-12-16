# 🔑 Gabarito · Caso Lago Feio

[🕵️ Caso Lago Feio](README.md) · [🏠 Início](../README.md)

> Tente **antes** de consultar. As respostas também são verificadas automaticamente dentro de cada notebook.

## Capítulo 00 · A história começa

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/00_a_historia_comeca.ipynb)

- 🔮 **Previsão 1:** `2`

## Capítulo 01 · A ocorrência

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/01_a_ocorrencia.ipynb)

- 🔮 **Previsão 1:** `int`
- 🔮 **Previsão 2:** `str`
- 🔮 **Previsão 3:** `30`

**🛠️ Construção 1.** 9 / 12 = 0,75; vezes 100 = 75,0.

```python
campos_preenchidos = 9
campos_obrigatorios = 12
resultado = round(campos_preenchidos / campos_obrigatorios * 100, 1)
print(resultado)
```

## Capítulo 02 · As primeiras providências

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/02_as_primeiras_providencias.ipynb)

- 🔮 **Previsão 1:** `Requisições pendentes`
- 🔮 **Previsão 2:** `Prazo próximo do fim.`

**🛠️ Construção 1.** A ordem importa: primeiro o caso mais completo.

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

## Capítulo 03 · O atendimento ao local

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/03_o_atendimento_ao_local.ipynb)

- 🔮 **Previsão 1:** `5`
- 🔮 **Previsão 2:** `12`

**🛠️ Construção 1.** Acumulador começa em 0 antes do for.

```python
horas_exames = [2, 3, 1, 4, 2]
total = 0
for h in horas_exames:
    total = total + h
resultado = total
print(resultado)
```

## Capítulo 04 · Os primeiros registros

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/04_os_primeiros_registros.ipynb)

- 🔮 **Previsão 1:** `Fragmento de tecido`
- 🔮 **Previsão 2:** `3`

**🛠️ Construção 1.** Lista vazia e três append, na ordem.

```python
resultado = []
resultado.append("Registro de ocorrência")
resultado.append("Requisição de perícia")
resultado.append("Requisição de exame")
print(resultado)
```

## Capítulo 05 · A linha do tempo

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/05_a_linha_do_tempo.ipynb)

- 🔮 **Previsão 1:** `4`
- 🔮 **Previsão 2:** `2`

**🛠️ Construção 1.** sorted ordena as tuplas pelo horário (HH:MM).

```python
novos = list(registros)
novos.append(("16:45", "Ponto F"))
novos.append(("07:10", "Ponto G"))
resultado = sorted(novos)
print(resultado)
```

## Capítulo 06 · Os desdobramentos

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/06_os_desdobramentos.ipynb)

- 🔮 **Previsão 1:** `60`
- 🔮 **Previsão 2:** `3`
- 🔮 **Previsão 3:** `3`

**🛠️ Construção 1.** Com os valores iniciais: 61.

```python
copia = dict(apreensoes)
copia["veiculos"] = 1
soma = 0
for q in copia.values():
    soma += q
resultado = soma
print(resultado)
```

## Capítulo 07 · Flagrantes e dados digitais

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/07_flagrantes_e_dados_digitais.ipynb)

- 🔮 **Previsão 1:** `3`
- 🔮 **Previsão 2:** `1110`

**🛠️ Construção 1.** 1110 + 150; 290 + 40; 47 + 5.

```python
copia = list(dados_digitais)
copia.append({"dispositivo": "CEL-004", "mensagens": 150, "imagens": 40, "videos": 5})
m, i, v = 0, 0, 0
for d in copia:
    m += d["mensagens"]
    i += d["imagens"]
    v += d["videos"]
resultado = (m, i, v)
print(resultado)
```

## Capítulo 08 · Revisando os registros

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/08_revisando_os_registros.ipynb)

- 🔮 **Previsão 1:** `ValueError`

**🛠️ Construção 1.** Tradução linha a linha: para→for, se→if.

```python
dados_digitais = [{"dispositivo": "CEL-001", "mensagens": 320}, {"dispositivo": "CEL-002", "mensagens": 580}, {"dispositivo": "CEL-003", "mensagens": 210}]
acima = 0
for d in dados_digitais:
    if d["mensagens"] > 300:
        acima = acima + 1
resultado = acima
print(resultado)
```

## Capítulo 09 · As 24 horas da delegacia

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/09_as_24_horas_da_delegacia.ipynb)

- 🔮 **Previsão 1:** `7`
- 🔮 **Previsão 2:** `28.6`

**🛠️ Construção 1.** 90 / 5 = 18,0.

```python
esperas = [12, 25, 8, 30, 15]
total = 0
for e in esperas:
    total = total + e
resultado = round(total / len(esperas), 1)
print(resultado)
```

## Capítulo 10 · Do dado ao conhecimento

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/10_do_dado_ao_conhecimento.ipynb)

- 🔮 **Previsão 1:** `3`
- 🔮 **Previsão 2:** `75.0`

## Capítulo 11 · Cada passo, uma função

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/11_cada_passo_uma_funcao.ipynb)

- 🔮 **Previsão 1:** `75.0`
- 🔮 **Previsão 2:** `3`

**🛠️ Construção 1.** 3 de 4 concluídos: 75,0. A função reaproveita contar_por e percentual, já testadas.

```python
teste = [{"situacao": "concluído"}, {"situacao": "em andamento"}, {"situacao": "concluído"}, {"situacao": "concluído"}]

def percentual_concluido(lista):
    concluidos = contar_por(lista, "situacao").get("concluído", 0)
    return percentual(concluidos, len(lista))

resultado = percentual_concluido(teste)
print(resultado)
```

## Desafio integrador

Gabarito comentado em notebook: [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/gabarito_desafio_integrador.ipynb)
