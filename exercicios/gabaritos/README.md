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

Respostas de referência para as [perguntas para a turma](../../instrutor/PERGUNTAS_PARA_A_TURMA.md):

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
