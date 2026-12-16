<div align="center">

[🏠 Início](../README.md) · [🟩 Parte 2](../PARTE_2.md) · [← 10 Listas](../10-listas/README.md) · **11 Tuplas** · [12 Dicionários →](../12-dicionarios/README.md) · [🕵️ Colab: cap. 05](../colab/README.md#capítulo-05--a-linha-do-tempo)

`🟩🟩🟩⬜⬜⬜ Parte 2 · módulo 11 de 14`

</div>

# 11 · Tuplas: um registro que não se desfaz

> **Objetivo:** agrupar valores que **andam juntos** (protocolo, data, unidade) num pacote **imutável**, desempacotá-los em variáveis e montar tabelas com **listas de tuplas**.

---

## 📇 Lista ou tupla?

Pense num **registro de protocolo já carimbado**: número, data e unidade formam um conjunto. Ninguém troca a data depois de registrada; se for preciso, abre-se **outro** registro. A tupla é esse registro.

| | Lista `[ ]` | Tupla `( )` |
|---|---|---|
| Ordem e índice | ✅ `x[0]` | ✅ `x[0]` |
| `len()` e `for` | ✅ | ✅ |
| Alterar, `append` | ✅ | ❌ **imutável** |
| Uso típico | coleção que **cresce** (notas lidas no laço) | registro **fixo** (protocolo e data) |

### ▶️ Criar e tentar alterar · [01_tupla.py](01_tupla.py)

```python
registro = ("PR-0042", "2026-12-01", "Unidade Alfa")    # dados fictícios

print(registro)
print(registro[0])           # índice, como na lista
print(len(registro))         # tamanho, como na lista

# Tentar alterar gera erro. O try/except mostra a mensagem sem interromper o programa.
try:
    registro[0] = "PR-9999"
except TypeError as erro:
    print("Não foi possível alterar:", erro)

# Compare com uma lista, que aceita alteração:
lista = ["PR-0042", "2026-12-01", "Unidade Alfa"]
lista[0] = "PR-9999"
print(lista)
```

> 🔮 **Antes de executar, preveja:** a linha `registro[0] = "PR-9999"` funciona?

```bash
python3 11-tuplas/01_tupla.py
```

<details>
<summary>👀 <b>Resultado esperado</b></summary>

```text
('PR-0042', '2026-12-01', 'Unidade Alfa')
PR-0042
3
Não foi possível alterar: 'tuple' object does not support item assignment
['PR-9999', '2026-12-01', 'Unidade Alfa']
```

</details>

> 💡 O `try`/`except` (já visto no `gestao.py` do [módulo 06](../06-aplicacoes-praticas/README.md)) só está aqui para **mostrar a mensagem** sem encerrar o programa. Sem ele, o Python pararia com `TypeError`.

> ✏️ **Mudança ao vivo:** tente `registro.append("x")`. Qual é a última linha do erro?

---

## 📦 Desempacotar · [02_desempacotar.py](02_desempacotar.py)

Cada valor da tupla vai para uma variável, **na mesma ordem**:

```python
registro = ("PR-0042", "2026-12-01", "Unidade Alfa")

protocolo, data, unidade = registro

print("Protocolo:", protocolo)
print("Data:", data)
print("Unidade:", unidade)
```

```bash
python3 11-tuplas/02_desempacotar.py
```

<details>
<summary>👀 <b>Resultado esperado</b></summary>

```text
Protocolo: PR-0042
Data: 2026-12-01
Unidade: Unidade Alfa
```

</details>

> 🤔 **Pergunta:** e se escrevêssemos `protocolo, data = registro` (duas variáveis para três valores)?

<details>
<summary>💡 <b>Resposta</b></summary>

`ValueError: too many values to unpack (expected 2)`. A quantidade de variáveis precisa ser **igual** à quantidade de valores.

</details>

---

## 🧾 Lista de tuplas: uma tabela · [03_lista_de_tuplas.py](03_lista_de_tuplas.py)

No módulo 10, nome e nota ficaram em **listas separadas**. Com tuplas, cada **linha** guarda os dois juntos, e o `for` desempacota cada linha.

```mermaid
flowchart LR
    L["resultados<br/>(lista)"] --> A["('Participante A', 8.5)"]
    L --> B["('Participante B', 6.0)"]
    L --> C["('Participante C', 9.5)"]
    L --> D["('Participante D', 7.0)"]
    A -.-> X["for nome, nota in resultados:"]
```

```python
resultados = [
    ("Participante A", 8.5),
    ("Participante B", 6.0),
    ("Participante C", 9.5),
    ("Participante D", 7.0),
]

# Percorrer, desempacotando cada tupla
for nome, nota in resultados:
    print(nome, "->", nota)

# A maior nota e de quem é
maior_nome, maior_nota = resultados[0]
for nome, nota in resultados:
    if nota > maior_nota:
        maior_nome = nome
        maior_nota = nota

print("Maior nota:", maior_nota, "de", maior_nome)
```

```bash
python3 11-tuplas/03_lista_de_tuplas.py
```

<details>
<summary>👀 <b>Resultado esperado</b></summary>

```text
Participante A -> 8.5
Participante B -> 6.0
Participante C -> 9.5
Participante D -> 7.0
Maior nota: 9.5 de Participante C
```

</details>

> 💡 É o mesmo algoritmo do "maior" do módulo 10, mas agora ele **lembra de quem** é a nota: quando a nota é trocada, o nome é trocado junto.

> ✏️ **Mudança ao vivo:** inclua `("Participante E", 9.8)` na lista e execute. Quem tem a maior nota agora?

---

<details>
<summary>📌 <b>Resumo em uma tela</b></summary>

![Comparação entre lista, tupla e dicionário](../assets/ilustracoes/lista-tupla-dicionario.svg)

- Tupla: `(v1, v2, ...)`. Tem ordem e índice, mas é **imutável**.
- **Desempacotar:** `a, b, c = tupla` (mesma quantidade de variáveis e valores).
- **Lista de tuplas** = tabela de registros; `for nome, nota in lista:` desempacota cada linha.

</details>

### ➡️ E agora?

Em `("PR-0042", "2026-12-01", "Unidade Alfa")` é preciso **lembrar** que a posição 1 é a data. E se cada valor tivesse uma **etiqueta com nome**, como os campos de um formulário? É o **dicionário**.

> 🕵️ **No laboratório virtual (Caso Lago Feio):** este conteúdo aparece no **Capítulo 05 · A linha do tempo**, com a história continuando de onde parou. [▶️ Abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/05_a_linha_do_tempo.ipynb) · [📖 Ler o capítulo no GitHub](../colab/README.md#capítulo-05--a-linha-do-tempo)

<div align="center">

[← 10 Listas](../10-listas/README.md) · [🏠 Início](../README.md) · [🟩 Parte 2](../PARTE_2.md) · **[12 Dicionários →](../12-dicionarios/README.md)**

</div>
