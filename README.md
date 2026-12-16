<div align="center">

![Python — Do Raciocínio à Execução](assets/banners/banner-principal.svg)

### Uma introdução ao pensamento computacional aplicada à Segurança Pública, Dados e Inteligência Artificial

`🟦 Parte 1 · do raciocínio ao primeiro programa` · `🟩 Parte 2 · repetição e estruturas de dados` · `🐍 Python 3` · `🐧 Ubuntu no WSL 2` · `📦 sem dependências externas` · `🔒 dados 100% fictícios`

</div>

> ## 💬 Programar é transformar raciocínio em instruções que um computador consegue executar.

Material **complementar, independente e não oficial** para participantes do MBA em Big Data e Inteligência Artificial (FGV/SEPOL). Não substitui as atividades acadêmicas. [Leia o aviso](DISCLAIMER.md).

**Não é preciso saber programar.** Se você já conferiu um documento, comparou registros ou decidiu o que fazer primeiro, já praticou o raciocínio que vamos transformar em código.

---

## 📚 Conteúdo do curso

O curso tem **duas partes**. Clique no título de cada uma para abrir a página dela, com o mapa e o percurso parada por parada.

### [🟦 Parte 1 · Do raciocínio ao primeiro programa](PARTE_1.md)

<sub>módulos 00–08</sub>

| Módulo | Assuntos |
|---|---|
| [**00 · Boas-vindas**](00-boas-vindas/README.md) | pensamento computacional no dia a dia |
| [**01 · Universo computacional**](01-universo-computacional/README.md) | hardware, sistema operacional, cliente-servidor, VM, contêiner, nuvem |
| [**02 · Ambiente de execução**](02-ambiente-de-execucao/README.md) | GitHub, WSL, Ubuntu, terminal, `git clone`, primeiro programa, `git diff` |
| [**03 · Variáveis e tipos**](03-variaveis-e-tipos/README.md) | `int`, `float`, `str`, `bool`, `type()`, conversões, `=` × `==` |
| [**04 · Operadores**](04-operadores/README.md) | aritméticos (`+ - * / // %`), comparação, `True`/`False` |
| [**05 · Lógica e condicionais**](05-logica-e-condicionais/README.md) ⭐ | fluxograma, `if`/`elif`/`else`, `and`/`or`/`not` |
| [**06 · Aplicações práticas**](06-aplicacoes-praticas/README.md) | Inteligência, Gestão, Operacional, Perícia |
| [**07 · Dados e IA**](07-conexao-com-dados-e-ia/README.md) | dados → informação → apoio à decisão; regra × IA |
| [**08 · Próximos passos**](08-proximos-passos/README.md) | trilha de estudos |

**▶ [Começar a Parte 1](00-boas-vindas/README.md)** · [📖 Página da Parte 1](PARTE_1.md) · [🏋️ Exercícios](exercicios/README.md)

### [🟩 Parte 2 · Repetição, estruturas de dados e funções](PARTE_2.md)

<sub>módulos 09–14</sub>

| Módulo | Assuntos |
|---|---|
| [**09 · Repetição**](09-repeticao/README.md) ⭐ | `while`, `for`/`range()`, contador, acumulador, sentinela, teste de mesa, repetição sem fim |
| [**10 · Listas**](10-listas/README.md) | índice, `append`, `len`, percorrer, média, contar, maior, lista de listas |
| [**11 · Tuplas**](11-tuplas/README.md) | imutabilidade, desempacotar, lista de tuplas |
| [**12 · Dicionários**](12-dicionarios/README.md) | chave e valor, `in`, `get`, percorrer, contar, somar por categoria |
| [**13 · Do português ao Python**](13-do-portugues-ao-python/README.md) | tradução lado a lado, `input()` é texto, maiúsculas, mensagens de erro |
| [**14 · Funções**](14-funcoes/README.md) | `def`, parâmetros, `return`, `print` × `return`, escopo, cada passo uma função, `assert` |

**▶ [Começar a Parte 2](09-repeticao/README.md)** · [📖 Página da Parte 2](PARTE_2.md) · [🏋️ Exercícios](exercicios/PARTE_2.md)

### [🕵️ Laboratório virtual · Caso Lago Feio](colab/README.md)

<sub>Google Colab · capítulos 00–11 · sem instalar nada</sub>

Uma só história fictícia acompanha o curso inteiro: a morte do Prefeito X, no município fictício de Lago Feio, contada pelos registros das equipes. Cada capítulo continua o anterior e pratica o conceito do módulo correspondente (variáveis → condicionais → repetição → listas → tuplas → dicionários → integração → funções), com formulários, previsões e verificação automática.

**▶ [Ler a história e abrir os capítulos](colab/README.md)** · [🔑 Gabarito](colab/GABARITO.md)

### [🧰 Manual de apoio · VS Code, Git, GitHub e Claude Code](manual/README.md)

<sub>PDF · 29 páginas · para quem nunca configurou um ambiente</sub>

A base que costuma faltar antes do código: instalar e configurar o VS Code, criar a conta e o repositório no GitHub (público ou privado), clonar, versionar com commit, push, pull e branches, e usar o Claude Code com limites e permissões. Traz telas oficiais inteiras, diagramas e passos numerados.

**▶ [Abrir o manual (PDF)](manual/Manual_de_Apoio_Desenvolvimento_com_IA.pdf)**

---

## 🏫 Como esta aula funciona

![O GitHub é a sala de aula; o terminal é o laboratório](assets/ilustracoes/sala-de-aula-e-laboratorio.svg)

| 🏫 Sala de aula: **esta página no GitHub** | 🧪 Laboratório: **terminal Ubuntu (WSL 2)** |
|---|---|
| ilustrações, fluxogramas e códigos | os mesmos códigos, executados de verdade |
| a pergunta antes de executar | a alteração feita ao vivo |
| o resultado esperado, para conferir | `git diff` mostrando o que mudou |

> Sem Python instalado? Acompanhe só pelo GitHub: cada página mostra o código **e** o resultado esperado.

Em cada código, seguimos o mesmo ciclo: **ninguém executa antes de prever.**

![Prever, Executar, Observar, Explicar, Modificar](assets/ilustracoes/ciclo-prever-executar.svg)

---

## 🧪 Execute no seu Ubuntu

Uma vez, para obter o material:

```bash
git clone https://github.com/eduardoandradej/python-do-raciocinio-a-execucao.git
cd python-do-raciocinio-a-execucao
bash ambiente/verificar_ambiente.sh
```

Depois, **sempre a partir da raiz do repositório**:

```bash
python3 02-ambiente-de-execucao/primeiro_programa.py
```

Não há dependências externas. Depois de clonados, os scripts funcionam **sem internet**. Para instalar WSL, Ubuntu, Git e Python, veja [ambiente/README.md](ambiente/README.md).

---

## 📚 Recursos

| Para quem | Material |
|---|---|
| 🎓 Participantes | [Exercícios da Parte 1](exercicios/README.md) · [Exercícios da Parte 2](exercicios/PARTE_2.md) · [Gabaritos](exercicios/gabaritos/README.md) · [Preparar o ambiente](ambiente/README.md) |
| 🔍 Manutenção | [Validação](VALIDACAO.md) · [CLAUDE.md](CLAUDE.md) · [AGENTS.md](AGENTS.md) · [Aviso](DISCLAIMER.md) |

> ℹ️ Os gabaritos ficam visíveis para quem tem acesso ao repositório. Tente resolver os exercícios antes de consultá-los.

<div align="center">

**[▶ Começar pelo módulo 00](00-boas-vindas/README.md)**

<sub>Material educacional independente · Licença Apache 2.0 · Todos os exemplos são fictícios</sub>

</div>
