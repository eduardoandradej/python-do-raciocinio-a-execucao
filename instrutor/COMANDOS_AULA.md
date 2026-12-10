# ⌨️ Comandos da aula

[🏠 Início](../README.md) · [Roteiro](ROTEIRO_90_MINUTOS.md) · [Guia](GUIA_DE_MEDIACAO.md) · [Perguntas](PERGUNTAS_PARA_A_TURMA.md) · **Comandos** · [Checklist](CHECKLIST_PRE_AULA.md)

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

## 🆘 Atalhos úteis

| Situação | Comando |
|---|---|
| Estou perdido em outra pasta | `cd ~/python-do-raciocinio-a-execucao` |
| Desfazer todas as alterações da demonstração | `git restore .` |
| Programa "travado" esperando entrada | `Ctrl+C` |
| Colar no terminal Ubuntu | `Ctrl+Shift+V` (ou botão direito) |
| Aumentar a fonte do terminal | `Ctrl` + `+` |
| Sair do nano salvando | `Ctrl+O`, `Enter`, `Ctrl+X` |
