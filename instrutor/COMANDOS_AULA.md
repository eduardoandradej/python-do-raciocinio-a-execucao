# ⌨️ Comandos da aula

[🏠 Início](../README.md) · [Roteiro](ROTEIRO_90_MINUTOS.md) · [Roteiro Parte 2](ROTEIRO_PARTE_2.md) · [Guia](GUIA_DE_MEDIACAO.md) · [Perguntas](PERGUNTAS_PARA_A_TURMA.md) · **Comandos** · [Checklist](CHECKLIST_PRE_AULA.md)

> Todos os comandos partem da **raiz** do repositório (`~/python-do-raciocinio-a-execucao`). Confira com `pwd`.
> 🟢 = percurso principal · ⚪ = complementar

## Antes da aula (uma vez)

```bash
cd ~
git clone https://github.com/eduardoandradej/python-do-raciocinio-a-execucao.git
cd python-do-raciocinio-a-execucao
bash ambiente/verificar_ambiente.sh
bash ambiente/testar_exemplos.sh
```

## 12–20 · Módulo 02 — ambiente 🟢

```bash
pwd
ls
git --version
python3 --version
git status
cat 02-ambiente-de-execucao/primeiro_programa.py
python3 02-ambiente-de-execucao/primeiro_programa.py
nano 02-ambiente-de-execucao/primeiro_programa.py
python3 02-ambiente-de-execucao/primeiro_programa.py
git diff
git status
git restore 02-ambiente-de-execucao/primeiro_programa.py
```

## 20–35 · Módulo 03 — variáveis e tipos

```bash
python3 03-variaveis-e-tipos/01_variaveis.py          # 🟢
python3 03-variaveis-e-tipos/02_tipos.py              # 🟢
python3 03-variaveis-e-tipos/03_conversoes.py         # ⚪
```

## 35–45 · Módulo 04 — operadores

```bash
python3 04-operadores/01_aritmeticos.py               # ⚪
python3 04-operadores/02_comparacoes.py               # 🟢
nano 04-operadores/02_comparacoes.py                  # processados = 30
python3 04-operadores/02_comparacoes.py
git diff
git restore 04-operadores/02_comparacoes.py
```

## 45–65 · Módulo 05 — lógica e condicionais 🟢

```bash
python3 05-logica-e-condicionais/01_saindo_de_casa.py
nano 05-logica-e-condicionais/01_saindo_de_casa.py    # guarda_chuva = True; depois chovendo = False
python3 05-logica-e-condicionais/01_saindo_de_casa.py
git restore 05-logica-e-condicionais/01_saindo_de_casa.py
python3 05-logica-e-condicionais/02_operadores_logicos.py
python3 05-logica-e-condicionais/03_condicionais.py
nano 05-logica-e-condicionais/03_condicionais.py      # pendencias = 0, 5, 6
python3 05-logica-e-condicionais/03_condicionais.py
git restore 05-logica-e-condicionais/03_condicionais.py
```

## 65–80 · Módulo 06 — aplicações

```bash
python3 06-aplicacoes-praticas/inteligencia.py        # 🟢 A
nano 06-aplicacoes-praticas/inteligencia.py           # fonte = "Registro de treinamento"
python3 06-aplicacoes-praticas/inteligencia.py
git diff
git restore 06-aplicacoes-praticas/inteligencia.py
python3 06-aplicacoes-praticas/gestao.py              # 🟢 B: digite 20 e 15; depois 20 e 21; depois abc
python3 06-aplicacoes-praticas/operacional.py         # ⚪
python3 06-aplicacoes-praticas/pericia.py             # ⚪
```

## Ao final

```bash
git status        # deve mostrar "nothing to commit, working tree clean"
```

## 🔁 Parte 2 · Encontro A — repetição e listas 🟢

```bash
python3 09-repeticao/02_enquanto.py
nano 09-repeticao/02_enquanto.py          # <= 5  ->  < 5 ; depois apagar a atualização
python3 09-repeticao/02_enquanto.py       # repetição sem fim: Ctrl+C
git diff
git restore 09-repeticao/02_enquanto.py
python3 09-repeticao/04_acumulador.py
python3 09-repeticao/05_repetir_ate_zero.py      # digitar 12, 8, 20, 0
python3 09-repeticao/06_contador_e_acumulador.py # digitar 15, 30, 20, 0
python3 09-repeticao/07_para_intervalo.py
python3 09-repeticao/09_contar_pares.py
python3 10-listas/01_criar_e_indice.py
python3 10-listas/02_adicionar_e_tamanho.py
python3 10-listas/04_media_contar_maior.py
python3 10-listas/05_lista_de_listas.py
```

⚪ Complementares: `09-repeticao/03_contagem_regressiva.py` · `08_tabuada.py` · `10_nenhuma_vez.py` · `10-listas/03_percorrer.py` · `06_ler_tres_numeros.py` (digitar 4, 10, 7)

## 🔁 Parte 2 · Encontro B — tuplas, dicionários e tradução 🟢

```bash
python3 11-tuplas/01_tupla.py
python3 11-tuplas/03_lista_de_tuplas.py
python3 12-dicionarios/01_chave_e_valor.py
python3 12-dicionarios/03_contar.py
python3 12-dicionarios/04_somar_por_categoria.py
python3 13-do-portugues-ao-python/01_media_duas_notas.py   # 7.5 e 8; depois 7,5 (ValueError)
python3 13-do-portugues-ao-python/02_tipos_e_input.py      # digitar 21
python3 13-do-portugues-ao-python/erros/01_nameerror.py
python3 13-do-portugues-ao-python/erros/02_syntaxerror.py
python3 13-do-portugues-ao-python/erros/04_typeerror.py
python3 13-do-portugues-ao-python/erros/07_keyerror.py
nano 13-do-portugues-ao-python/erros/01_nameerror.py       # Total -> total
python3 13-do-portugues-ao-python/erros/01_nameerror.py
git diff
git restore 13-do-portugues-ao-python/erros/01_nameerror.py
```

⚪ Complementares: `11-tuplas/02_desempacotar.py` · `12-dicionarios/02_percorrer.py` · `13-do-portugues-ao-python/03_maiusculas.py` · demais arquivos de `erros/`

## 🆘 Atalhos úteis

| Situação | Comando |
|---|---|
| Estou perdido em outra pasta | `cd ~/python-do-raciocinio-a-execucao` |
| Desfazer todas as alterações da demonstração | `git restore .` |
| Programa "travado" esperando entrada | digite o valor e `Enter`, ou `Ctrl+C` |
| Repetição sem fim | `Ctrl+C` |
| Colar no terminal Ubuntu | `Ctrl+Shift+V` (ou botão direito) |
| Aumentar a fonte do terminal | `Ctrl` + `+` |
| Sair do nano salvando | `Ctrl+O`, `Enter`, `Ctrl+X` |
