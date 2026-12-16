<div align="center">

[🏠 Início](../README.md) · [🟦 Parte 1](../PARTE_1.md) · [← 01 Universo computacional](../01-universo-computacional/README.md) · **02 Ambiente de execução** · [03 Variáveis e tipos →](../03-variaveis-e-tipos/README.md) · [🕵️ Colab: cap. 00](../colab/README.md#capítulo-00--a-história-começa)

`🟨🟨🟨⬜⬜⬜⬜⬜ módulo 02 de 08`

</div>

# 02 · Nosso ambiente de execução

> **Objetivo:** distinguir as ferramentas e executar o primeiro programa.
> **Diretriz da aula:** o GitHub é a nossa **sala de aula**; o terminal é o nosso **laboratório**.

![GitHub como sala de aula e terminal como laboratório](../assets/ilustracoes/sala-de-aula-e-laboratorio.svg)

## 🖥️ O computador da aula

![Windows, WSL 2, Ubuntu, terminal, Git e Python](../assets/diagramas/ambiente-da-aula.svg)

| Peça | O que é | Analogia |
|---|---|---|
| **Windows** | sistema operacional do computador | o prédio |
| **WSL 2** | recurso do Windows que executa um Linux de verdade, numa VM leve e integrada | uma sala anexa, com estrutura própria |
| **Ubuntu** | a distribuição Linux que usamos | o mobiliário escolhido para a sala |
| **Terminal** | a janela onde digitamos comandos | o balcão de atendimento |
| **Shell (bash)** | o programa que lê e interpreta os comandos | o atendente do balcão |
| **Python 3** | a linguagem **e** o interpretador que executa nossos arquivos `.py` | o executor das instruções |
| **Git** | ferramenta que registra versões dos arquivos | o livro de protocolo |
| **GitHub** | site que hospeda repositórios Git | o arquivo central compartilhado |
| **Repositório** | a pasta do projeto com o histórico de versões | o processo, com todas as suas folhas |

### Git ≠ GitHub

![Git é a ferramenta local; GitHub é o site que hospeda](../assets/ilustracoes/git-vs-github.svg)

<details>
<summary>📌 <b>Resumo em uma tela</b></summary>

![O ambiente da aula](../assets/diagramas/06-wsl.svg)

</details>

## 🔎 Lendo o terminal

![Partes de uma linha de terminal: usuário, computador, pasta, comando, argumento e saída](../assets/ilustracoes/anatomia-do-terminal.svg)

---

## 🧪 Laboratório: a sequência da aula

![Ciclo: clonar, entrar, listar, executar, alterar, executar de novo, comparar e resumir](../assets/diagramas/ciclo-do-laboratorio.svg)

Comandos da demonstração. **Copie da página e cole no terminal Ubuntu.** No Ubuntu, use `Ctrl+Shift+V` para colar.

### Passo 1 · Obter o repositório (antes da aula, uma vez)

```bash
cd ~
git clone https://github.com/eduardoandradej/python-do-raciocinio-a-execucao.git
```

### Passo 2 · Entrar na pasta e se localizar

```bash
cd python-do-raciocinio-a-execucao
pwd
ls
```

<details>
<summary>👀 Resultado esperado</summary>

```text
/home/SEU_USUARIO/python-do-raciocinio-a-execucao
00-boas-vindas             05-logica-e-condicionais   10-listas                  CLAUDE.md      ambiente
01-universo-computacional  06-aplicacoes-praticas     11-tuplas                  DISCLAIMER.md  assets
02-ambiente-de-execucao    07-conexao-com-dados-e-ia  12-dicionarios             LICENSE        exercicios
03-variaveis-e-tipos       08-proximos-passos         13-do-portugues-ao-python  README.md
04-operadores              09-repeticao               AGENTS.md                  VALIDACAO.md
```

`pwd` mostra **onde você está** (*print working directory*). `ls` lista **o que existe ali**. A disposição em colunas varia com a largura da janela.
</details>

### Passo 3 · Conferir as ferramentas

```bash
git --version
python3 --version
git status
```

<details>
<summary>👀 Resultado esperado</summary>

```text
git version 2.x.x
Python 3.x.x
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

Os números de versão variam. Se o Ubuntu estiver em português, as mensagens do Git aparecem traduzidas.
</details>

### Passo 4 · Ver e executar o primeiro programa

```bash
cat 02-ambiente-de-execucao/primeiro_programa.py
python3 02-ambiente-de-execucao/primeiro_programa.py
```

O [código](primeiro_programa.py), sem os comentários:

```python
print("Bem-vindos ao universo da programação!")
print("Dados, tecnologia e inteligência.")
```

> 🤔 **Antes de executar:** o que vai aparecer na tela? As aspas vão aparecer?

<details>
<summary>👀 Resultado esperado</summary>

```text
Bem-vindos ao universo da programação!
Dados, tecnologia e inteligência.
```

`print()` mostra um valor na tela. As aspas não aparecem: elas só indicam ao Python onde o texto começa e termina.
</details>

### Passo 5 · Alterar ao vivo

```bash
nano 02-ambiente-de-execucao/primeiro_programa.py
```

Troque `"Dados, tecnologia e inteligência."` por `"Python na Segurança Pública."`. Salve com `Ctrl+O`, confirme com `Enter` e saia com `Ctrl+X`.

### Passo 6 · Executar de novo e comparar com o Git

```bash
python3 02-ambiente-de-execucao/primeiro_programa.py
git diff
git status
```

<details>
<summary>👀 Resultado esperado</summary>

```text
Bem-vindos ao universo da programação!
Python na Segurança Pública.
```

```diff
@@ -6,4 +6,4 @@
 print("Bem-vindos ao universo da programação!")
-print("Dados, tecnologia e inteligência.")
+print("Python na Segurança Pública.")
```

```text
Changes not staged for commit:
        modified:   02-ambiente-de-execucao/primeiro_programa.py
```

O `git diff` (trecho acima; o cabeçalho completo também mostra o nome do arquivo) mostra a linha antiga (`-`) e a nova (`+`). O `git status` lista os arquivos modificados. O Git **percebeu** a mudança, mas ainda não a **registrou** no histórico: isso exigiria um *commit*, que fica fora desta aula.
</details>

### Passo 7 · Desfazer (para deixar tudo pronto para o próximo módulo)

```bash
git restore 02-ambiente-de-execucao/primeiro_programa.py
git status
```

> 💡 Esse é o ciclo que vamos repetir na aula inteira: **executar → alterar → executar → comparar**.

<details>
<summary>🛠️ <b>Complementar:</b> instalar WSL 2, Ubuntu, Git e Python</summary>

O passo a passo completo está em [ambiente/README.md](../ambiente/README.md). Em resumo, no **PowerShell do Windows**:

```powershell
wsl --install -d Ubuntu
```

Depois, já no **Ubuntu**:

```bash
sudo apt update
sudo apt install -y git python3 nano
bash ambiente/verificar_ambiente.sh
```

</details>

---

### ➡️ E agora?

O computador executou duas linhas e mostrou dois **textos**. Mas um programa de verdade trabalha com **informações**: quantidades, distâncias, nomes, confirmações. Como o Python guarda e diferencia cada uma delas?

> 🕵️ **No laboratório virtual (Caso Lago Feio):** este conteúdo aparece no **Capítulo 00 · A história começa**, com a história continuando de onde parou. [▶️ Abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/00_a_historia_comeca.ipynb) · [📖 Ler o capítulo no GitHub](../colab/README.md#capítulo-00--a-história-começa)

<div align="center">

[← 01 Universo computacional](../01-universo-computacional/README.md) · [🏠 Início](../README.md) · [🟦 Parte 1](../PARTE_1.md) · **[03 Variáveis e tipos →](../03-variaveis-e-tipos/README.md)**

</div>
