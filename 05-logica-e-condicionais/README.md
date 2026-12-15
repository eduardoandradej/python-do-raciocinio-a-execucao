<div align="center">

[🏠 Início](../README.md) · [🟦 Parte 1](../PARTE_1.md) · [← 04 Operadores](../04-operadores/README.md) · **05 Lógica e condicionais** · [06 Aplicações práticas →](../06-aplicacoes-praticas/README.md) · [🕵️ Colab: cap. 02](../colab/README.md#capítulo-02--as-primeiras-providências)

`🟨🟨🟨🟨🟨🟨⬜⬜ módulo 05 de 08` · ⭐ **núcleo da aula**

</div>

# 05 · Lógica e tomada de decisões

> **Objetivo:** descrever decisões como **condições** e prever qual caminho o programa vai seguir.
> **Mundo real → fluxograma → código → execução.**

---

## 🏠 Situação 1 — Saindo de casa

Toda manhã você executa um pequeno algoritmo sem perceber:

```mermaid
flowchart TD
    A([Hora de sair]) --> B{Está chovendo?}
    B -->|Sim| C{Tenho guarda-chuva?}
    B -->|Não| E{Tenho os documentos?}
    C -->|Sim| D[Levar guarda-chuva]
    C -->|Não| F[Buscar alternativa:<br/>capa, carona...]
    D --> E
    F --> E
    E -->|Não| G[Voltar e pegar]
    G --> H{Estou atrasado?}
    E -->|Sim| H
    H -->|Sim| I[Sair direto]
    H -->|Não| J[Tomar um café e sair]
```

> 💡 **Fluxograma** é a representação visual de um algoritmo: os **losangos** são perguntas de sim ou não, os **retângulos** são ações, e as **setas** mostram o caminho.

Vamos começar pela primeira pergunta.

### Uma decisão, dois caminhos: `if` / `else`

```python
esta_chovendo = True

if esta_chovendo:
    print("Levar guarda-chuva.")
else:
    print("Sair sem guarda-chuva.")
```

![Anatomia do if: condição, dois-pontos, recuo, blocos e linha fora do bloco](../assets/ilustracoes/anatomia-do-if.svg)

```mermaid
flowchart LR
    A{esta_chovendo?} -->|True| B["print('Levar guarda-chuva.')"]
    A -->|False| C["print('Sair sem guarda-chuva.')"]
    B --> D["print('Fechar a porta.')"]
    C --> D
```

### Três caminhos: o fluxograma completo da chuva

![Fluxograma: está chovendo? tem guarda-chuva?](../assets/diagramas/09-decisoes.svg)

```python
chovendo = True
guarda_chuva = False

if not chovendo:
    print("Sair normalmente")
elif guarda_chuva:
    print("Levar guarda-chuva")
else:
    print("Buscar alternativa")
```

### ▶️ Executar · [01_saindo_de_casa.py](01_saindo_de_casa.py)

```bash
python3 05-logica-e-condicionais/01_saindo_de_casa.py
```

> 🤔 **O que vocês acham que acontecerá quando eu executar este programa?** Uma resposta para cada parte.

<details>
<summary>👀 Resultado esperado</summary>

```text
Levar guarda-chuva.
Fechar a porta.
Buscar alternativa
```

Na Parte 2, `not chovendo` é `False` e `guarda_chuva` é `False`, então sobra o `else`.
</details>

> ✏️ **Ao vivo:** mude `guarda_chuva = False` para `True`. E depois `chovendo = False`. Preveja antes de cada execução.

| `chovendo` | `guarda_chuva` | Caminho executado | Saída da Parte 2 |
|---|---|---|---|
| `False` | qualquer | `if not chovendo` | `Sair normalmente` |
| `True` | `True` | `elif guarda_chuva` | `Levar guarda-chuva` |
| `True` | `False` | `else` | `Buscar alternativa` |

---

## 🔗 Situação 2 — Condições combinadas: `and`, `or`, `not`

Antes de sair, você confere **documentos E chaves**. Para não se molhar, basta **guarda-chuva OU capa**. E, se **NÃO** está atrasado, dá tempo de um café.

![and como porta com duas fechaduras, or como duas portas, not como interruptor inversor](../assets/ilustracoes/and-or-not.svg)

| A | B | `A and B` | `A or B` | `not A` |
|---|---|---|---|---|
| `False` | `False` | `False` | `False` | `True` |
| `False` | `True` | `False` | `True` | `True` |
| `True` | `False` | `False` | `True` | `False` |
| `True` | `True` | **`True`** | `True` | `False` |

```python
documentos = True
chaves = True

if documentos and chaves:
    print("Itens conferidos.")
else:
    print("Verificar os itens faltantes.")
```

### ▶️ Executar · [02_operadores_logicos.py](02_operadores_logicos.py)

```bash
python3 05-logica-e-condicionais/02_operadores_logicos.py
```

<details>
<summary>👀 Resultado esperado</summary>

```text
Itens conferidos.
Ao menos um item: True
Faltam documentos: False

True  and True  = True
True  and False = False
True  or  False = True
False or  False = False
not True        = False
```

</details>

> ✏️ **Ao vivo:** `chaves = False`. A primeira linha muda? E a segunda (`documentos or chaves`)?

<details>
<summary>📌 <b>Resumo em uma tela</b></summary>

![Combinar condições](../assets/diagramas/10-logica.svg)

</details>

---

## 🗂️ Situação 3 — Na atividade profissional

Os mesmos operadores organizam **conferências administrativas**: equipamentos recebidos, campos obrigatórios preenchidos, documentos protocolados, registros periciais completos, informações faltantes, pendências a priorizar.

```python
registro_completo = True
material_identificado = False

if registro_completo and material_identificado:
    print("Checklist documental completo.")
else:
    print("Necessária conferência humana.")
```

```mermaid
flowchart LR
    A{registro_completo<br/>and<br/>material_identificado?} -->|True| B[Checklist documental completo]
    A -->|False| C[Necessária conferência humana]
```

> 🛡️ **Limite ético e profissional.** Os exemplos desta aula **organizam conferências**. Eles **não decidem** sobre abordagem policial, suspeição, culpabilidade, uso da força, diagnósticos ou conclusões periciais. Procedimentos operacionais, jurídicos e periciais exigem **avaliação humana, contexto, protocolos institucionais e responsabilidade profissional**.

---

## 🚦 Situação 4 — Múltiplas condições: `if` / `elif` / `else`

```python
pendencias = 8

if pendencias == 0:
    print("Nenhuma pendência.")
elif pendencias <= 5:
    print("Até cinco pendências.")
else:
    print("Mais de cinco pendências.")
```

```mermaid
flowchart TD
    A[pendencias = 8] --> B{pendencias == 0?}
    B -->|True| C[Nenhuma pendência.]
    B -->|False| D{pendencias <= 5?}
    D -->|True| E[Até cinco pendências.]
    D -->|False| F[Mais de cinco pendências.]
```

O Python testa **de cima para baixo** e executa **apenas o primeiro** bloco cuja condição é verdadeira. Os demais são ignorados.

### ▶️ Executar · [03_condicionais.py](03_condicionais.py)

```bash
python3 05-logica-e-condicionais/03_condicionais.py
```

<details>
<summary>👀 Resultado esperado</summary>

```text
Necessária conferência humana.
Mais de cinco pendências.
```

</details>

> 🤔 **Desafio oral:** o que acontece com `pendencias = 0`? E com `5`? E com `6`? Por que testar o zero **primeiro**?

| `pendencias` | `== 0`? | `<= 5`? | Saída |
|---|---|---|---|
| `0` | ✅ | (não testa) | `Nenhuma pendência.` |
| `5` | ❌ | ✅ | `Até cinco pendências.` |
| `6` | ❌ | ❌ | `Mais de cinco pendências.` |
| `8` | ❌ | ❌ | `Mais de cinco pendências.` |

> 💡 Se `<= 5` viesse primeiro, o zero cairia em "até cinco" e a mensagem "nenhuma pendência" nunca apareceria. **A ordem das perguntas faz parte da lógica.**

---

### ➡️ E agora?

Você já tem as peças: **dados** (módulo 03), **cálculos e comparações** (04) e **decisões** (05). Vamos montá-las em pequenos programas inspirados na rotina de Inteligência, Gestão, Operacional e Perícia.

> 🕵️ **No laboratório virtual (Caso Rio Morto):** este conteúdo aparece no **Capítulo 02 · As primeiras providências**, com a história continuando de onde parou. [▶️ Abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/02_as_primeiras_providencias.ipynb) · [📖 Ler o capítulo no GitHub](../colab/README.md#capítulo-02--as-primeiras-providências)

<div align="center">

[← 04 Operadores](../04-operadores/README.md) · [🏠 Início](../README.md) · [🟦 Parte 1](../PARTE_1.md) · **[06 Aplicações práticas →](../06-aplicacoes-praticas/README.md)**

</div>
