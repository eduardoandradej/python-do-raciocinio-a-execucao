# ✅ Gabaritos

[🏠 Início](../../README.md) · [← Exercícios](../README.md) · **Gabaritos**

> Tente resolver antes de olhar. Os arquivos `.py` podem ser executados a partir da raiz do repositório:
> `python3 exercicios/gabaritos/ex01_tipos.py`

| # | Resposta | Arquivo |
|---|---|---|
| 1 | Tipos `int`, `float`, `str`, `bool` | [ex01_tipos.py](ex01_tipos.py) |
| 2 | `20` é soma; `1010` é concatenação; `10 + "10"` gera `TypeError` | [ex02_numero_ou_texto.py](ex02_numero_ou_texto.py) |
| 3 | `45 - 33 = 12` pendências; `73.3 %` concluído | [ex03_pendencias.py](ex03_pendencias.py) |
| 4 | Ver tabela abaixo | [01_saindo_de_casa.py](../../05-logica-e-condicionais/01_saindo_de_casa.py) |
| 5 | Só `True and True` → `Registro conferido.` | [ex05_dois_campos.py](ex05_dois_campos.py) |
| 6 | Ver tabela abaixo | [gestao.py](../../06-aplicacoes-praticas/gestao.py) |
| 7 | a) Presença não comprova conteúdo: avaliar a fonte é trabalho humano. b) Uma regra explícita não aprende padrões por si só. | — |
| 8 | 5 → dentro · 8 e 10 → próximo do fim · 12 → vencido | [ex08_prazo.py](ex08_prazo.py) |
| 9 | `abc` → informe inteiro · `-3` → inválido · `25` → faltam 15 · `40` → atingida | [ex09_carga_horaria.py](ex09_carga_horaria.py) |

### Exercício 4 — caminhos da chuva (Parte 2)

| `chovendo` | `guarda_chuva` | Saída |
|---|---|---|
| `False` | qualquer | `Sair normalmente` |
| `True` | `True` | `Levar guarda-chuva` |
| `True` | `False` | `Buscar alternativa` |

### Exercício 6 — programa de gestão

| Recebidas | Concluídas | Saída |
|---|---|---|
| 20 | 20 | `Pendências: 0` · `Concluído: 100.0 %` · `Nenhuma pendência.` |
| 20 | 15 | `Pendências: 5` · `Concluído: 75.0 %` · `Até cinco pendências.` |
| 20 | 10 | `Pendências: 10` · `Concluído: 50.0 %` · `Mais de cinco pendências.` |
| 20 | 21 | `Contagens incoerentes.` |
| abc | — | `Informe números inteiros.` |

## Perguntas orais

Respostas de referência para as perguntas feitas ao longo dos módulos:

1. Exemplos: conferir campos, documentos, prazos e materiais.
2. Em um servidor (físico, virtual ou em contêiner, eventualmente na nuvem); o navegador é o cliente.
3. Git versiona arquivos no computador; GitHub hospeda repositórios Git e apoia a colaboração.
4. Não. Aspas só delimitam o texto.
5. Porque identifica, não mede; como número, os zeros à esquerda se perdem.
6. `20` e `1010`.
7. `=` atribui (ordem); `==` compara (pergunta, responde `True`/`False`).
8. `pendentes > 10` → `False`; `== 0` → `True`; `!= 0` → `False`; `processados >= recebidos` → `True`.
9. `Levar guarda-chuva`.
10. `and`: quando ambas as condições são verdadeiras. `or`: quando pelo menos uma é verdadeira.
11. Porque zero também é `<= 5`; testado depois, nunca apareceria "Nenhuma pendência".
12. Não. Presença não comprova veracidade.
13. A gestão. O programa só aplica o limite que lhe foi dado.
14. Não. Regras explícitas automatizam sem aprender; IA envolve modelos que aprendem ou geram a partir de dados.
15. Resposta aberta: é a condição para usar IA com responsabilidade.
16. Exemplos: conferir uma pilha de documentos, checar itens de um inventário, revisar uma lista de prazos.
17. `6`: é o teste `6 <= 5` (falso) que encerra a repetição.
18. O primeiro dá o valor inicial à condição; o segundo é a **atualização**. Sem ele, a repetição não termina.
19. 9 (de 1 a 9; o fim não entra).
20. Índice 3 (posição humana = índice + 1).
21. Para que a resposta seja sempre um valor da própria lista; com valores negativos, começar com 0 daria resposta errada.
22. Quando os valores formam um registro fixo, que não deve ser alterado (protocolo e data, por exemplo).
23. Pela chave: se já existe, altera; se não existe, inclui.
24. `KeyError` na primeira vez em que cada tipo aparece.
25. A última: o tipo do erro e a mensagem. Depois, o número da linha.

---

## Parte 2

Gabaritos dos [exercícios da Parte 2](../PARTE_2.md). Os que usam `input()` mostram entre parênteses o que foi digitado.

| # | Resposta | Arquivo |
|---|---|---|
| P2-01 | `1` a `5`, um por linha | [p2_01_contar_enquanto.py](p2_01_contar_enquanto.py) |
| P2-02 | `Soma: 15` | [p2_02_somar_1_a_5.py](p2_02_somar_1_a_5.py) |
| P2-03 | `10` a `0` e `Encerrado.`; com `for`: `range(10, -1, -1)` | [p2_03_regressiva.py](p2_03_regressiva.py) |
| P2-04 | (5, 10, 0) → `Soma: 15`; (0) → `Soma: 0` | [p2_04_somar_ate_zero.py](p2_04_somar_ate_zero.py) |
| P2-05 | (8, 0, 9.5, -1) → `Notas lidas: 3` · `Média: 5.83`. A sentinela é `-1` porque `0` é uma nota válida | [p2_05_media_sentinela.py](p2_05_media_sentinela.py) |
| P2-06 | (9) → `9 x 1 = 9` … `9 x 10 = 90` | [p2_06_tabuada.py](p2_06_tabuada.py) |
| P2-07 | `Soma de 1 a 100: 5050`; o fim é `101` porque o fim não entra | [p2_07_soma_1_a_100.py](p2_07_soma_1_a_100.py) |
| P2-08 | `3, 6, …, 30` · `Quantidade de múltiplos de 3: 10`; bônus: `range(3, 31, 3)` | [p2_08_multiplos_de_3.py](p2_08_multiplos_de_3.py) |
| P2-09 | `Média: 16.0` | [p2_09_media_lista.py](p2_09_media_lista.py) |
| P2-10 | `Notas 7 ou mais: 4 de 6` (6.9 não conta) | [p2_10_quantas_7_ou_mais.py](p2_10_quantas_7_ou_mais.py) |
| P2-11 | `Maior: -1` · `Menor: -8`. Começando com `0`, o "maior" seria 0, que nem está na lista | [p2_11_maior_sem_max.py](p2_11_maior_sem_max.py) |
| P2-12 | (3; 4, 9, 2) → `Lista: [4, 9, 2]` · `Tamanho: 3` · `2`, `9`, `4` | [p2_12_ler_para_lista.py](p2_12_ler_para_lista.py) |
| P2-13 | Equipe 1 → 5.5 · Equipe 2 → 6.0 · Equipe 3 → 4.0 · geral 5.17; `horas[1][3]` = `2` | [p2_13_media_de_cada_pessoa.py](p2_13_media_de_cada_pessoa.py) |
| P2-14 | `VT-07`, `2019`, `84500`; próxima revisão em `90000` | [p2_14_desempacotar.py](p2_14_desempacotar.py) |
| P2-15 | `Menor tempo: 15 min, da Equipe 2` | [p2_15_menor_tempo.py](p2_15_menor_tempo.py) |
| P2-16 | `Vagas restantes: 3`; `False`; `a definir` | [p2_16_ficha.py](p2_16_ficha.py) |
| P2-17 | `aberto -> 4` · `concluído -> 2` · `em análise -> 1` | [p2_17_contar_situacoes.py](p2_17_contar_situacoes.py) |
| P2-18 | `papel A4 -> 15` · `toner -> 3` · `caneta -> 50` · `Mais unidades: caneta (50)` | [p2_18_somar_por_material.py](p2_18_somar_por_material.py) |
| P2-19 | (4, 8, 6, 10, 0) → `Média: 7.0` · `Acima da média: 2` | [p2_19_traducao.py](p2_19_traducao.py) |
| P2-20 | Ver a ordem dos erros abaixo | [p2_20_corrigir_erros.py](p2_20_corrigir_erros.py) |
| P2-21 | `90` · `90` · `Testes ok.` | [p2_21_converter_minutos.py](p2_21_converter_minutos.py) |
| P2-22 | `no prazo` · `no prazo` · `vencido` · `Testes ok.` | [p2_22_situacao_prazo.py](p2_22_situacao_prazo.py) |
| P2-23 | `58` · `-1` · `Testes ok.` Começando em `0`, `[-5, -1, -8]` daria `0`, que nem está na lista | [p2_23_maior_com_funcao.py](p2_23_maior_com_funcao.py) |
| P2-24 | `aberto -> 3` · `concluído -> 1` · `em análise -> 1` · `Testes ok.` | [p2_24_contar_com_funcao.py](p2_24_contar_com_funcao.py) |
| P2-25 | Ver os dois erros abaixo | [p2_25_corrigir_funcoes.py](p2_25_corrigir_funcoes.py) |

### P2-20 — os quatro erros, na ordem em que aparecem

| Execução | Última linha da mensagem | Correção |
|---|---|---|
| 1ª | `SyntaxError: expected ':'` | `for i in range(3):` |
| 2ª | `AttributeError: 'list' object has no attribute 'adicionar'` | `lista.append(valor)` |
| 3ª | `NameError: name 'Total' is not defined. Did you mean: 'total'?` | `total = total + valor` |
| 4ª | `NameError: name 'Lista' is not defined. Did you mean: 'lista'?` | `len(lista)` |
| 5ª | `Lista: [8, 12, 10]` · `Média: 10.0` | ✅ |

### P2-25 — os dois erros de função

| Execução | O que aparece | Causa e correção |
|---|---|---|
| 1ª | `Soma: 4`, depois `1.0`, `Média: None` e, na última linha, `TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'` | **Sem mensagem para a soma**: o `return total` está dentro do `for` e devolve só o primeiro valor. Alinhe o `return` com o `for` |
| 2ª | `Soma: 28`, depois `7.0`, `Média: None` e o mesmo `TypeError` | `media` usa `print` e devolve `None`. Troque `print(...)` por `return ...` |
| 3ª | `Soma: 28` · `Média: 7.0` · `Média + 1: 8.0` · `Testes ok.` | ✅ |
