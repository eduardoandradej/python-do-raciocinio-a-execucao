<div align="center">

[🏠 Início](../README.md) · [🟩 Parte 2](../PARTE_2.md) · [← 11 Tuplas](../11-tuplas/README.md) · **12 Dicionários** · [13 Do português ao Python →](../13-do-portugues-ao-python/README.md) · [🕵️ Colab: cap. 06](../colab/README.md#capítulo-06--os-desdobramentos)

`🟩🟩🟩🟩⬜⬜ Parte 2 · módulo 12 de 14`

</div>

# 12 · Dicionários: buscar pelo nome do campo

> **Objetivo:** guardar dados como **pares chave → valor**, ler e alterar **pelo nome do campo**, percorrer, e usar o dicionário para **contar** e **somar por categoria**.

---

## 🗂️ Uma ficha com etiquetas

Um formulário não diz "o campo número 2"; diz **"Unidade:"**. O dicionário funciona assim: cada valor tem uma **etiqueta (chave)**.

![Dicionário como ficha com etiquetas](../assets/ilustracoes/dicionario-fichario.svg)

| Pergunta | Lista / tupla | Dicionário |
|---|---|---|
| Como acesso? | pela **posição**: `registro[1]` | pela **chave**: `registro["unidade"]` |
| Símbolo | `[ ]` / `( )` | `{ chave: valor }` |
| Chave que não existe | `IndexError` | `KeyError` |

### ▶️ Chave e valor · [01_chave_e_valor.py](01_chave_e_valor.py)

```python
registro = {
    "protocolo": "PR-0042",
    "unidade": "Alfa",
    "pendencias": 3,
}

print(registro)
print(registro["unidade"])                 # ler pela chave

# Alterar um valor existente e incluir uma chave nova: mesma escrita
registro["pendencias"] = 2                 # altera
registro["responsavel"] = "Servidor B"     # inclui
print(registro)

# A chave existe?  ->  in
print("situacao" in registro)              # False
print("unidade" in registro)               # True

# Ler uma chave que não existe com [ ] gera KeyError.
# get() devolve um valor padrão em vez de erro:
print(registro.get("situacao", "não informada"))
```

```bash
python3 12-dicionarios/01_chave_e_valor.py
```

<details>
<summary>👀 <b>Resultado esperado</b></summary>

```text
{'protocolo': 'PR-0042', 'unidade': 'Alfa', 'pendencias': 3}
Alfa
{'protocolo': 'PR-0042', 'unidade': 'Alfa', 'pendencias': 2, 'responsavel': 'Servidor B'}
False
True
não informada
```

</details>

> 🤔 **Pergunta:** `registro["pendencias"] = 2` e `registro["responsavel"] = "Servidor B"` têm a **mesma escrita**. Como o Python sabe se é para alterar ou incluir?

<details>
<summary>💡 <b>Resposta</b></summary>

Pela chave: se ela **já existe**, o valor é substituído; se **não existe**, o par é criado. Por isso cada chave aparece **uma única vez** no dicionário.

</details>

> ✏️ **Mudança ao vivo:** troque a última linha por `print(registro["situacao"])` e execute. Leia a última linha: `KeyError: 'situacao'`. Depois volte para o `get`.

---

## 🚶 Percorrer um dicionário · [02_percorrer.py](02_percorrer.py)

```python
notas = {"Participante A": 8.5, "Participante B": 6.0, "Participante C": 9.5}

# Percorrer as chaves
for nome in notas:
    print(nome)

# Percorrer chave e valor juntos com items()
for nome, nota in notas.items():
    print(nome, "tirou", nota)

# A maior nota num dicionário
maior_nome = ""
maior_nota = -1
for nome, nota in notas.items():
    if nota > maior_nota:
        maior_nome = nome
        maior_nota = nota
print("Maior nota:", maior_nota, "de", maior_nome)
```

```bash
python3 12-dicionarios/02_percorrer.py
```

<details>
<summary>👀 <b>Resultado esperado</b></summary>

```text
Participante A
Participante B
Participante C
Participante A tirou 8.5
Participante B tirou 6.0
Participante C tirou 9.5
Maior nota: 9.5 de Participante C
```

</details>

> 💡 `items()` entrega **pares (chave, valor)**, e o `for` os desempacota como as tuplas do módulo 11. Aqui `maior_nota` começa em `-1` porque as notas vão de 0 a 10; com valores sem limite conhecido, comece pelo primeiro elemento (módulo 10).

---

## 🧮 Contar com dicionário · [03_contar.py](03_contar.py)

Situação fictícia: tipos de documentos recebidos no protocolo durante o dia. **Quantos de cada tipo?** Cada tipo vira uma **chave**; o valor é o **contador** daquele tipo.

![Contar com dicionário: volta a volta](../assets/ilustracoes/contar-com-dicionario.svg)

```mermaid
flowchart TD
    A["contagem = {}"] --> B{"próximo tipo?"}
    B -->|há| C{"tipo in contagem?"}
    C -->|sim| D["contagem[tipo] = contagem[tipo] + 1"]
    C -->|não| E["contagem[tipo] = 1"]
    D --> B
    E --> B
    B -->|acabou| F["print(contagem)"]
```

```python
recebidos = ["ofício", "memorando", "ofício", "requisição", "ofício", "memorando"]

contagem = {}
for tipo in recebidos:
    if tipo in contagem:
        contagem[tipo] = contagem[tipo] + 1    # já vimos este tipo: soma 1
    else:
        contagem[tipo] = 1                     # primeira vez: começa em 1
    print("leu", tipo, "->", contagem)         # passo a passo

print("Resultado:", contagem)
```

```bash
python3 12-dicionarios/03_contar.py
```

<details>
<summary>👀 <b>Resultado esperado</b></summary>

```text
leu ofício -> {'ofício': 1}
leu memorando -> {'ofício': 1, 'memorando': 1}
leu ofício -> {'ofício': 2, 'memorando': 1}
leu requisição -> {'ofício': 2, 'memorando': 1, 'requisição': 1}
leu ofício -> {'ofício': 3, 'memorando': 1, 'requisição': 1}
leu memorando -> {'ofício': 3, 'memorando': 2, 'requisição': 1}
Resultado: {'ofício': 3, 'memorando': 2, 'requisição': 1}
```

</details>

> 🤔 **Pergunta:** o que aconteceria sem o `if tipo in contagem`, escrevendo direto `contagem[tipo] = contagem[tipo] + 1`?

<details>
<summary>💡 <b>Resposta</b></summary>

Na primeira volta, `contagem["ofício"]` ainda não existe: `KeyError: 'ofício'`. O `if` trata a **primeira vez** de cada tipo.

</details>

---

## ➕ Somar por categoria · [04_somar_por_categoria.py](04_somar_por_categoria.py)

Agora o valor de cada chave é um **acumulador**. Os registros são **tuplas** (área, horas), e `get(area, 0)` substitui o `if`: "o valor atual, ou 0 se a chave ainda não existe".

```python
registros = [
    ("Gestão", 8),
    ("Perícia", 12),
    ("Gestão", 4),
    ("Inteligência", 6),
    ("Perícia", 3),
]

horas_por_area = {}
for area, horas in registros:
    horas_por_area[area] = horas_por_area.get(area, 0) + horas

for area, total in horas_por_area.items():
    print(area, "->", total, "h")
```

```bash
python3 12-dicionarios/04_somar_por_categoria.py
```

<details>
<summary>👀 <b>Resultado esperado</b></summary>

```text
Gestão -> 12 h
Perícia -> 15 h
Inteligência -> 6 h
```

</details>

| volta | `area` | `horas` | `get(area, 0)` | `horas_por_area` depois |
|---|---|---|---|---|
| 1 | Gestão | 8 | 0 | `{'Gestão': 8}` |
| 2 | Perícia | 12 | 0 | `{'Gestão': 8, 'Perícia': 12}` |
| 3 | Gestão | 4 | 8 | `{'Gestão': 12, 'Perícia': 12}` |
| 4 | Inteligência | 6 | 0 | `{..., 'Inteligência': 6}` |
| 5 | Perícia | 3 | 12 | `{'Gestão': 12, 'Perícia': 15, 'Inteligência': 6}` |

> 🔗 **Ponte com a Parte 1:** este é o "agrupar e somar" que planilhas e ferramentas de dados fazem (o [módulo 07](../07-conexao-com-dados-e-ia/README.md) falou de dados estruturados). Aqui você vê **o que acontece por dentro**, linha a linha.

> ✏️ **Mudança ao vivo:** acrescente `("Gestão", 2)` à lista. Antes de executar, diga qual linha da saída muda e para quanto.

---

## 🧭 Lista, tupla ou dicionário?

![Comparação entre lista, tupla e dicionário](../assets/ilustracoes/lista-tupla-dicionario.svg)

<details>
<summary>🎯 <b>Qual estrutura você usaria?</b></summary>

| Situação | Estrutura | Por quê |
|---|---|---|
| Os tempos de atendimento digitados até o 0 | **lista** | coleção que cresce, em ordem |
| Uma coordenada fictícia (latitude, longitude) | **tupla** | par fixo, não muda |
| A ficha de um protocolo (número, unidade, situação) | **dicionário** | campos com nome |
| Quantos documentos de cada tipo | **dicionário** | tipo → contador |
| Uma tabela de (nome, nota) | **lista de tuplas** | várias linhas fixas |

</details>

---

## ⚠️ Erros comuns

| Sintoma | Causa provável | Correção |
|---|---|---|
| `KeyError: 'situacao'` | Chave inexistente (ou escrita diferente: `"Unidade"` ≠ `"unidade"`) | Use `in` para testar ou `get(chave, padrão)` |
| Esperava um valor, veio só o nome | `for x in dicionario:` percorre **as chaves** | Use `for chave, valor in dicionario.items():` |
| Um valor "sumiu" | A mesma chave foi atribuída duas vezes: a segunda **substitui** a primeira | Chaves são únicas; para acumular, some ao valor anterior |

---

<details>
<summary>📌 <b>Resumo em uma tela</b></summary>

- Dicionário: `{chave: valor, ...}`. Acesso **pela chave**, não pela posição.
- `d[chave] = valor` **altera** (se existe) ou **inclui** (se não existe).
- `chave in d` pergunta se existe; `d.get(chave, padrão)` lê sem erro; `d[chave_inexistente]` gera `KeyError`.
- `for chave, valor in d.items():` percorre os pares.
- **Contar:** tipo → contador. **Somar por categoria:** categoria → acumulador.

</details>

### ➡️ E agora?

Você já conhece as estruturas principais. O último passo é **traduzir com segurança** o que foi pensado em português estruturado para Python, e **ler as mensagens de erro** quando a tradução escorrega.

> 🕵️ **No laboratório virtual (Caso Lago Feio):** este conteúdo aparece no **Capítulo 06 · Os desdobramentos** (Flagrantes e dados digitais), com a história continuando de onde parou. [▶️ Abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/06_os_desdobramentos.ipynb) · [📖 Ler o capítulo no GitHub](../colab/README.md#capítulo-06--os-desdobramentos)

<div align="center">

[← 11 Tuplas](../11-tuplas/README.md) · [🏠 Início](../README.md) · [🟩 Parte 2](../PARTE_2.md) · **[13 Do português ao Python →](../13-do-portugues-ao-python/README.md)**

</div>
