# 🔑 Gabarito · Caso Rio Morto

[🕵️ Caso Rio Morto](README.md) · [🧪 Laboratório virtual](../README.md)

> Tente **antes** de consultar. As respostas também são verificadas automaticamente dentro de cada notebook. Dados fictícios.

## Capítulo 00 · A história começa

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap00_a_historia_comeca.ipynb)

- 🔮 **Previsão 1:** `bool`

**🛠️ Construção 1.** Texto entre aspas: str.

```python
resultado = "IP-0062/2026-DFRM"
print(resultado, type(resultado))
```


## Capítulo 01 · A ocorrência

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap01_a_ocorrencia.ipynb)

- 🔮 **Previsão 1:** `Requisições pendentes`

**🛠️ Construção 1.** and exige todas as condições verdadeiras.

```python
campos = 12
pericia = True
ml = True
if campos == 12 and pericia and ml:
    resultado = "pronto para encaminhar"
else:
    resultado = "pendente"
print(resultado)
```


## Capítulo 02 · As primeiras constatações

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap02_as_primeiras_constatacoes.ipynb)

- 🔮 **Previsão 1:** `VST-05 aparelho celular`

**🛠️ Construção 1.** Depois do append são 6.

```python
resultado = len(vestigios)
print(resultado)
```


## Capítulo 03 · Os registros da investigação

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap03_os_registros_da_investigacao.ipynb)

- 🔮 **Previsão 1:** `2`

**🛠️ Construção 1.** Quarta tupla (índice 3), terceiro campo (índice 2).

```python
resultado = depoimentos[3][2]
print(resultado)
```


## Capítulo 04 · Processando informações

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap04_processando_informacoes.ipynb)

- 🔮 **Previsão 1:** `18`

**🛠️ Construção 1.** DIL-03 e DIL-05.

```python
pendentes = 0
for ident, situacao, h in diligencias:
    if situacao == "pendente":
        pendentes = pendentes + 1
resultado = pendentes
print(resultado)
```


## Capítulo 05 · A dimensão temporal

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap05_a_dimensao_temporal.ipynb)

- 🔮 **Previsão 1:** `4`

**🛠️ Construção 1.** Terceiro registro, segundo campo.

```python
resultado = registros[2][1]
print(resultado)
```


## Capítulo 06 · A inteligência policial

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap06_a_inteligencia_policial.ipynb)

- 🔮 **Previsão 1:** `3`

**🛠️ Construção 1.** Mesmo padrão de por_origem, agora pela posição 2 da tupla.

```python
contagem = {}
for ident, origem, tipo_doc in documentos:
    contagem[tipo_doc] = contagem.get(tipo_doc, 0) + 1
resultado = contagem
print(resultado)
```


## Capítulo 07 · Os desdobramentos da investigação

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap07_os_desdobramentos.ipynb)

- 🔮 **Previsão 1:** `19`

**🛠️ Construção 1.** Filtrar com if e juntar com append.

```python
lacres = []
for m in materiais:
    if m["equipe"] == "Equipe 2":
        lacres.append(m["lacre"])
resultado = lacres
print(resultado)
```


## Capítulo 08 · Os dados digitais

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap08_os_dados_digitais.ipynb)

- 🔮 **Previsão 1:** `3`

**🛠️ Construção 1.** O último da lista ordenada tem a maior hora.

```python
resultado = ordenados[-1][0]
print(resultado)
```


## Capítulo 09 · Conectando as informações

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap09_conectando_as_informacoes.ipynb)

- 🔮 **Previsão 1:** `3`

**🛠️ Construção 1.** LC-1005 só no auto; LC-1006 só no depósito.

```python
resultado = sorted(sem_deposito + sem_auto)
print(resultado)
```


## Capítulo 10 · Do dado ao conhecimento

[▶️ abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/caso-rio-morto/cap10_do_dado_ao_conhecimento.ipynb)

- 🔮 **Previsão 1:** `60.0`

**🛠️ Construção 1.** Filtro por situação.

```python
em_andamento = []
for l in laudos:
    if l["situacao"] == "em andamento":
        em_andamento.append(l["id"])
resultado = em_andamento
print(resultado)
```

