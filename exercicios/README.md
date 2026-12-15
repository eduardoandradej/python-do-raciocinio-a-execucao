# 🏋️ Exercícios de fixação

[🏠 Início](../README.md) · [08 Próximos passos](../08-proximos-passos/README.md) · **Exercícios da Parte 1** · [Gabaritos](gabaritos/README.md) · [🏋️ Exercícios da Parte 2 →](PARTE_2.md)

> Para depois da aula, ou para quem terminar antes. **Preveja o resultado antes de executar.**
> Crie seus arquivos numa pasta própria, por exemplo `mkdir -p ~/meus-exercicios`, e edite com `nano`. Todos os dados devem ser fictícios.

| # | Tema | Nível | Módulo |
|---|---|---|---|
| 1 | Tipos de dados | 🟢 | [03](../03-variaveis-e-tipos/README.md) |
| 2 | Número ou texto | 🟢 | [03](../03-variaveis-e-tipos/README.md) |
| 3 | Cálculo de pendências | 🟢 | [04](../04-operadores/README.md) |
| 4 | Todos os caminhos da chuva | 🟡 | [05](../05-logica-e-condicionais/README.md) |
| 5 | Conferência de dois campos | 🟡 | [05](../05-logica-e-condicionais/README.md) |
| 6 | Testar o programa de gestão | 🟡 | [06](../06-aplicacoes-praticas/README.md) |
| 7 | Reflexão: campo, veracidade e IA | 🟢 | [06](../06-aplicacoes-praticas/README.md) · [07](../07-conexao-com-dados-e-ia/README.md) |
| 8 | Prazo de atendimento | 🟡 | [05](../05-logica-e-condicionais/README.md) |
| 9 | Desafio: carga horária com `input()` | 🔴 | [06](../06-aplicacoes-praticas/README.md) |

---

### 1 · Tipos de dados 🟢
Declare uma quantidade inteira, uma distância decimal, o nome de uma unidade fictícia e um booleano. Imprima o tipo de cada um com `type()`.

### 2 · Número ou texto 🟢
Compare `10 + 10` e `"10" + "10"`. Explique a diferença com suas palavras. O que acontece com `10 + "10"`?

### 3 · Cálculo de pendências 🟢
Foram recebidos **45** registros e concluídos **33**. Calcule as pendências e o percentual concluído (arredonde para uma casa decimal).

### 4 · Todos os caminhos da chuva 🟡
Execute [`01_saindo_de_casa.py`](../05-logica-e-condicionais/01_saindo_de_casa.py) alterando `chovendo` e `guarda_chuva` até passar pelos **três** caminhos da Parte 2. Monte uma tabela com as combinações e as saídas.

### 5 · Conferência de dois campos 🟡
Escreva uma condição que verifica dois campos booleanos de um registro fictício (`data_conferida` e `assinatura_conferida`). Se ambos forem verdadeiros: `"Registro conferido."`. Senão: `"Conferência pendente."`. Teste as quatro combinações.

### 6 · Testar o programa de gestão 🟡
Execute [`gestao.py`](../06-aplicacoes-praticas/gestao.py) com as entradas abaixo. **Escreva a previsão antes** de cada execução.

| Recebidas | Concluídas | Sua previsão |
|---|---|---|
| 20 | 20 | |
| 20 | 15 | |
| 20 | 10 | |
| 20 | 21 | |
| abc | — | |

### 7 · Reflexão 🟢
a) Por que um campo preenchido não garante que a informação é verdadeira?
b) Por que um `if`, sozinho, não é Inteligência Artificial?

### 8 · Prazo de atendimento 🟡
Uma demanda fictícia tem `prazo_dias = 10`. Dado `dias_decorridos`, mostre:
- `"Dentro do prazo."` se faltarem **mais de 2** dias;
- `"Prazo próximo do fim."` se faltarem **0, 1 ou 2** dias;
- `"Prazo vencido."` se os dias decorridos passarem do prazo.

Teste com 5, 8, 10 e 12.

### 9 · Desafio: carga horária com `input()` 🔴
Peça a quantidade de horas de capacitação concluídas (número inteiro). A carga mínima fictícia é **40 h**.
- Entrada inválida (`abc`) → `"Informe um número inteiro."`
- Número negativo → `"Valor inválido."`
- Menos de 40 → mostre quantas horas faltam.
- 40 ou mais → `"Carga horária mínima atingida."`

---

[🏠 Início](../README.md) · **[Ver gabaritos →](gabaritos/README.md)**
