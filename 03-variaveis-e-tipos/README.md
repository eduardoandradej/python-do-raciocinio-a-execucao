<div align="center">

[🏠 Início](../README.md) · [🟦 Parte 1](../PARTE_1.md) · [← 02 Ambiente](../02-ambiente-de-execucao/README.md) · **03 Variáveis e tipos** · [04 Operadores →](../04-operadores/README.md) · [🕵️ Colab: cap. 01](../colab/README.md#capítulo-01--a-ocorrência)

`🟨🟨🟨🟨⬜⬜⬜⬜ módulo 03 de 08`

</div>

# 03 · Variáveis e tipos de dados

> **Objetivo:** distinguir **nomes**, **valores** e **tipos**, e entender por que o tipo muda o que se pode fazer com um dado.

## 🛢️ Antes do código: recipientes

Imagine um almoxarifado com um tonel de água, um tonel de óleo, um galão de combustível, uma caixa de documentos e um interruptor. Cada conteúdo tem características próprias e admite certas operações: você mede o combustível em litros, conta os baldes de água, lê as etiquetas dos documentos. E **não mistura água com óleo**.

![Recipientes etiquetados representando int, float, str, bool e None](../assets/ilustracoes/recipientes-e-tipos.svg)

> 🧭 **Na sua rotina:** quantidade de ocorrências é uma **contagem**. Distância percorrida é uma **medida**. Unidade e protocolo são **identificadores**. "Documentação completa?" é **sim ou não**. "Laudo ainda não emitido" é a **ausência** de um valor.

> ⚠️ **Limite da analogia:** a memória não tem tonéis. Em Python, a variável é um **nome que referencia um valor**. O valor tem tipo; o nome pode passar a referenciar outro valor, de outro tipo.

![Variáveis como etiquetas que apontam para valores na memória](../assets/ilustracoes/variaveis-na-memoria.svg)

---

## 🧩 Os cinco tipos fundamentais

| Tipo | Significa | Exemplo | Uso profissional (fictício) |
|---|---|---|---|
| `int` | número inteiro | `15` | quantidade de ocorrências |
| `float` | número com parte decimal | `12.5` | distância em km |
| `str` | texto (*string*) | `"Unidade Alfa"` | nome da unidade, protocolo |
| `bool` | verdadeiro ou falso | `True` / `False` | campo conferido? |
| `None` | ausência de valor | `None` | resultado ainda pendente |

- Python **não tem um tipo `char`**: `"A"` é uma `str` de tamanho 1.
- Decimais usam **ponto**: `12.5`, e não `12,5`.
- `None`, `0`, `False` e `""` significam coisas diferentes: "não há valor", "zero", "não" e "texto vazio".

```python
quantidade_ocorrencias = 15
distancia_km = 12.5
unidade = "Unidade Alfa"
documentacao_completa = True
resultado_pendente = None
```

![Cartões com nome, valor, tipo e uso de cada variável](../assets/ilustracoes/cartoes-de-variaveis.svg)

### ▶️ Executar · [01_variaveis.py](01_variaveis.py)

```bash
python3 03-variaveis-e-tipos/01_variaveis.py
```

> 🤔 **Preveja:** a última linha do arquivo é `quantidade_ocorrencias = quantidade_ocorrencias + 1`. Que número aparece no final?

<details>
<summary>👀 Resultado esperado</summary>

```text
Unidade: Unidade Alfa
Ocorrências registradas: 15
Distância percorrida (km): 12.5
Documentação completa? True
Resultado: None
<class 'int'>
Após um novo registro: 16
```

O `=` não é uma equação matemática. Ele diz: *calcule o lado direito (15 + 1) e associe o resultado ao nome da esquerda*.
</details>

> ✏️ **Ao vivo:** troque `15` por `"15"` (com aspas) e execute de novo. O tipo mudou? E a última linha? Dá erro (`TypeError`): não se soma texto com número.

<details>
<summary>📌 <b>Resumo em uma tela</b></summary>

![Variáveis e tipos de dados](../assets/diagramas/07-recipientes.svg)

</details>

---

## 🎯 A provocação: número ou texto?

```python
numero = 10
texto = "10"
```

Parecem iguais na tela. **Mas são iguais para o Python?**

```python
print(10 + 10)
print("10" + "10")
```

> 🤔 **Preveja antes de abrir.**

<details>
<summary>👀 Resultado</summary>

```text
20
1010
```

</details>

![O + soma números e junta textos; = atribui e == compara](../assets/ilustracoes/numero-ou-texto.svg)

### `=` não é `==`

| Escrita | Nome | Lê-se | Resultado |
|---|---|---|---|
| `pendencias = 3` | atribuição | "associe 3 ao nome pendencias" | nenhum; é uma ordem |
| `pendencias == 3` | comparação | "pendencias é igual a 3?" | `True` ou `False` |

### ▶️ Executar · [02_tipos.py](02_tipos.py)

```bash
python3 03-variaveis-e-tipos/02_tipos.py
```

<details>
<summary>👀 Resultado esperado</summary>

```text
<class 'int'>
<class 'float'>
<class 'str'>
<class 'bool'>
<class 'NoneType'>
20
1010
True
False
```

O último `False` vem de `10 == "10"`: um número nunca é igual a um texto, mesmo quando "parecem" iguais.
</details>

---

## 🔄 Conversões e identificadores

Dados chegam muitas vezes como **texto**: do teclado, de planilhas, de sistemas. Converter é trocar o tipo de forma consciente.

| Função | Converte para | Exemplo | Resultado |
|---|---|---|---|
| `int()` | inteiro | `int("10")` | `10` |
| `float()` | decimal | `float("12.5")` | `12.5` |
| `str()` | texto | `str(10)` | `"10"` |

> 🪪 **Por que protocolos, matrículas e códigos costumam ser texto?**
> Porque **identificam**, não **medem**. Ninguém soma dois protocolos. E, como número, `"0012"` vira `12`: os zeros à esquerda, que fazem parte do identificador, se perdem.

### ▶️ Executar · [03_conversoes.py](03_conversoes.py)

```bash
python3 03-variaveis-e-tipos/03_conversoes.py
```

<details>
<summary>👀 Resultado esperado</summary>

```text
20
1010
25.0
True
0012
12
```

Atenção ao `True`: `bool("False")` dá `True`, porque **qualquer texto não vazio vale True**. Para interpretar "sim/não" digitado, compare o texto (`resposta == "sim"`) em vez de usar `bool()`.
</details>

---

### ➡️ E agora?

Temos dados com tipos. O próximo passo é **fazer algo com eles**: somar, subtrair, calcular percentuais e, principalmente, **comparar**. É a comparação que vai permitir ao programa tomar decisões.

> 🕵️ **No laboratório virtual (Caso Lago Feio):** este conteúdo aparece no **Capítulo 01 · A ocorrência**, com a história continuando de onde parou. [▶️ Abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/01_a_ocorrencia.ipynb) · [📖 Ler o capítulo no GitHub](../colab/README.md#capítulo-01--a-ocorrência)

<div align="center">

[← 02 Ambiente](../02-ambiente-de-execucao/README.md) · [🏠 Início](../README.md) · [🟦 Parte 1](../PARTE_1.md) · **[04 Operadores →](../04-operadores/README.md)**

</div>
