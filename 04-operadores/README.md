<div align="center">

[🏠 Início](../README.md) · [🟦 Parte 1](../PARTE_1.md) · [← 03 Variáveis e tipos](../03-variaveis-e-tipos/README.md) · **04 Operadores** · [05 Lógica e condicionais →](../05-logica-e-condicionais/README.md) · [🕵️ Colab: cap. 01](../colab/README.md#capítulo-01--a-ocorrência)

`🟨🟨🟨🟨🟨⬜⬜⬜ módulo 04 de 08`

</div>

# 04 · Operadores

> **Objetivo:** calcular e comparar e perceber que **toda comparação é uma pergunta de sim ou não**.

## 📥 Antes do código: o controle do setor

Chegaram **30** documentos. A equipe processou **18**. Quantos faltam? Mais de 10? Já acabou?

Você faz essas contas e comparações de cabeça todos os dias. O Python faz igual, com símbolos chamados **operadores**.

![Operadores aritméticos e de comparação com exemplos e resultados](../assets/ilustracoes/operadores.svg)

| Símbolo | Operação | Exemplo | Resultado |
|---|---|---|---|
| `+` `-` | soma, subtração | `30 - 18` | `12` |
| `*` `/` | multiplicação, divisão | `450 / 12` | `37.5` |
| `//` `%` | divisão inteira, resto | `13 // 5` · `13 % 5` | `2` · `3` |
| `>` `<` `>=` `<=` | maior, menor, maior ou igual, menor ou igual | `12 > 10` | `True` |
| `==` `!=` | igual, diferente | `12 == 0` | `False` |

> 💡 A divisão `/` **sempre** gera `float` (`12 / 3` → `4.0`). Dividir por zero gera erro. Use parênteses para deixar clara a ordem das operações.

---

## ➕ Calcular · [01_aritmeticos.py](01_aritmeticos.py)

```python
recebidos = 30
processados = 18

pendentes = recebidos - processados

print("Pendências:", pendentes)
```

```bash
python3 04-operadores/01_aritmeticos.py
```

> 🤔 **Preveja:** quantas pendências? E o percentual concluído?

<details>
<summary>👀 Resultado esperado</summary>

```text
Pendências: 12
Saldo de materiais: 65
Total de integrantes: 12
Tempo médio (min): 37.5
Percentual concluído: 60.0 %
```

Saldo: 120 + 40 − 95 = 65. Tempo médio: 450 ÷ 12 = 37.5. Percentual: 18 ÷ 30 × 100 = 60.0.
</details>

---

## ⚖️ Comparar · [02_comparacoes.py](02_comparacoes.py)

```python
print(pendentes > 10)
print(pendentes == 0)
```

```bash
python3 04-operadores/02_comparacoes.py
```

> 🤔 **Preveja:** com 12 pendências, o que sai em cada linha?

<details>
<summary>👀 Resultado esperado</summary>

```text
Pendências: 12
True
False
True
False
Dentro do prazo? True
```

</details>

> ✏️ **Ao vivo:** abra o arquivo, mude `processados = 18` para `processados = 30` e execute de novo. Quais respostas se invertem?
>
> ```bash
> nano 04-operadores/02_comparacoes.py
> python3 04-operadores/02_comparacoes.py
> git diff
> ```
>
> <details><summary>👀 Depois da alteração</summary>
>
> ```text
> Pendências: 0
> False
> True
> False
> True
> Dentro do prazo? True
> ```
>
> Ao final, desfaça com `git restore 04-operadores/02_comparacoes.py`.
> </details>

<details>
<summary>📌 <b>Resumo em uma tela</b></summary>

![Os operadores transformam dados](../assets/diagramas/08-operadores.svg)

</details>

---

### ➡️ E agora?

`True` e `False` são respostas, mas uma resposta sozinha não faz nada. **O que o programa deve fazer quando a resposta é `True`? E quando é `False`?** Esse é o coração da aula.

> 🕵️ **No laboratório virtual (Caso Rio Morto):** este conteúdo aparece no **Capítulo 01 · A ocorrência**, com a história continuando de onde parou. [▶️ Abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/01_a_ocorrencia.ipynb) · [📖 Ler o capítulo no GitHub](../colab/README.md#capítulo-01--a-ocorrência)

<div align="center">

[← 03 Variáveis e tipos](../03-variaveis-e-tipos/README.md) · [🏠 Início](../README.md) · [🟦 Parte 1](../PARTE_1.md) · **[05 Lógica e condicionais →](../05-logica-e-condicionais/README.md)**

</div>
