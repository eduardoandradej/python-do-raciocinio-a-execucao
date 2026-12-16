<div align="center">

[🏠 Início](README.md) · [← 🟦 Parte 1](PARTE_1.md) · **🟩 Parte 2**

</div>

# 🟩 Parte 2 · Repetição, estruturas de dados e funções

`módulos 09–14`

Na Parte 1, o programa andava em linha reta e fazia bifurcações (`if`). Na Parte 2 ele ganha **voltas** (repetição) e **memória para vários valores** (listas, tuplas e dicionários). Depois, você traduz o **português estruturado** para Python, aprende a **ler mensagens de erro** e, no fim, dá **nome** a cada passo do algoritmo com **funções**.

```mermaid
flowchart LR
    P1["Parte 1<br/>sequência e decisão"] --> M9["09<br/>Repetição"]
    M9 --> M10["10<br/>Listas"]
    M10 --> M11["11<br/>Tuplas"]
    M11 --> M12["12<br/>Dicionários"]
    M12 --> M13["13<br/>Do português<br/>ao Python"]
    M13 --> M14["14<br/>Funções"]
    M14 -.-> EX["🏋️ Exercícios<br/>da Parte 2"]
```

| Módulo | Pergunta que ele responde |
|---|---|
| [**09 · Repetição**](09-repeticao/README.md) ⭐ | Como repetir sem copiar código, e quando parar? |
| [**10 · Listas**](10-listas/README.md) | Como guardar e percorrer vários valores? |
| [**11 · Tuplas**](11-tuplas/README.md) | Como manter juntos valores que formam um registro? |
| [**12 · Dicionários**](12-dicionarios/README.md) | Como buscar pelo nome do campo, contar e somar por categoria? |
| [**13 · Do português ao Python**](13-do-portugues-ao-python/README.md) | Como traduzir o algoritmo e entender os erros? |
| [**14 · Funções**](14-funcoes/README.md) | Como dar nome a cada passo, devolver resultados e testar? |
| [**🏋️ Exercícios da Parte 2**](exercicios/PARTE_2.md) | Consigo resolver sozinho? |


> 🕵️ **Laboratório virtual:** pratique no Colab com uma só história, o [Caso Lago Feio](colab/README.md). Os módulos 09–13 aparecem nos capítulos 03 a 08, e o módulo 14 no capítulo 11; cada módulo indica o seu capítulo.

## 09 · Repetição ⭐

![Anatomia do while: início, condição e atualização](assets/ilustracoes/anatomia-do-while.svg)

Conferir uma pilha de documentos é repetir: *enquanto* houver documento, pegue, confira, separe. Em Python, `while` repete **enquanto** a condição for verdadeira; `for ... in range()` repete um número **conhecido** de vezes. **Contador** e **acumulador** contam e somam; o **teste de mesa** confere tudo no papel.

```python
soma = 0
for numero in range(1, 6):
    soma = soma + numero
print("Soma de 1 a 5:", soma)
```

**[▶ Abrir o módulo 09](09-repeticao/README.md)**

> ⬇️ *Somamos os valores, mas eles se perderam. Como guardá-los?*

## 10 · Listas

![Lista como fileira de escaninhos numerados](assets/ilustracoes/lista-escaninhos.svg)

Uma lista guarda vários valores **em ordem**, numa única variável. O índice começa em **0**; `append` acrescenta; `len` conta. Com repetição: média, contagem, maior valor e até **tabelas** (lista de listas).

**[▶ Abrir o módulo 10](10-listas/README.md)**

> ⬇️ *E para manter nome e nota sempre juntos?*

## 11 · Tuplas

`("PR-0042", "2026-12-01", "Unidade Alfa")`: um registro **imutável**. Desempacotar (`protocolo, data, unidade = registro`) e listas de tuplas formam tabelas legíveis.

**[▶ Abrir o módulo 11](11-tuplas/README.md)**

> ⬇️ *E se cada valor tivesse uma etiqueta com nome?*

## 12 · Dicionários

![Contar com dicionário: cada tipo vira uma chave](assets/ilustracoes/contar-com-dicionario.svg)

`{"unidade": "Alfa", "pendencias": 3}`: busca **pela chave**. É a ferramenta para **contar por tipo** e **somar por categoria**, o "agrupar" que as ferramentas de dados fazem.

**[▶ Abrir o módulo 12](12-dicionarios/README.md)**

> ⬇️ *Hora de juntar tudo e traduzir com segurança.*

## 13 · Do português estruturado ao Python

![A troca de palavras: do português estruturado ao Python](assets/ilustracoes/portugues-para-python.svg)

`escreva → print`, `leia → input`, `se/senão se/senão → if/elif/else`, `enquanto → while`, `para … em intervalo → for … in range`, `adicionar → append`, `tamanho → len`; colchetes, operadores, dois-pontos e recuo são os mesmos. As armadilhas: `input()` devolve texto, maiúsculas importam, o bloco é o recuo. E quando der erro: **leia a última linha**.

**[▶ Abrir o módulo 13](13-do-portugues-ao-python/README.md)**

> ⬇️ *O programa cresceu. Como dar nome a cada passo e testá-lo sozinho?*

## 14 · Funções

![Anatomia da função: def, parâmetros, corpo, return e chamada](assets/ilustracoes/anatomia-da-funcao.svg)

`def media(nota1, nota2):` cria a função; `media(7, 9)` a chama; `return` **devolve** o resultado (e `print` não é `return`). Funções podem ter decisão, repetição e chamar outras funções: **cada passo do algoritmo, uma função**, testada com `assert`.

```python
def soma(numeros):
    total = 0
    for numero in numeros:
        total = total + numero
    return total

print(soma([7, 9, 5, 8]))
```

**[▶ Abrir o módulo 14](14-funcoes/README.md)** · **[🏋️ Exercícios da Parte 2](exercicios/PARTE_2.md)**

---

<div align="center">

[← 🟦 Parte 1](PARTE_1.md) · **[▶ Começar pelo módulo 09](09-repeticao/README.md)** · [🏋️ Exercícios da Parte 2](exercicios/PARTE_2.md)

[🏠 Voltar ao início](README.md)

</div>
