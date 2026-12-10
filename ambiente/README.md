# 🛠️ Preparação do laboratório: WSL 2, Ubuntu, Git e Python

[🏠 Início](../README.md) · [02 Ambiente de execução](../02-ambiente-de-execucao/README.md) · **Preparação do ambiente**

> **Complementar, fora dos 90 minutos.** Faça antes da aula. Não instale nada durante o encontro.

![Windows, WSL 2, Ubuntu, terminal, Git e Python](../assets/diagramas/ambiente-da-aula.svg)

## 1 · Instalar WSL 2 e Ubuntu (no Windows)

Abra o **PowerShell como administrador** e execute:

```powershell
wsl --install -d Ubuntu
```

Reinicie o computador se for solicitado. Depois, confira:

```powershell
wsl -l -v
```

A coluna `VERSION` deve mostrar **2** para o Ubuntu. Abra o **Ubuntu** no menu Iniciar. Na primeira vez, ele pede um **nome de usuário e uma senha do Linux**, que não precisam ser iguais aos do Windows.

> Em computadores institucionais, a instalação pode depender de permissões de administrador ou de políticas da TI. Siga as orientações locais.

## 2 · Instalar Git, Python e nano (no Ubuntu)

```bash
sudo apt update
sudo apt install -y git python3 nano
```

O Ubuntu normalmente já traz o `python3`. O comando acima apenas garante que ele está presente.

## 3 · Obter o repositório

```bash
cd ~
git clone https://github.com/eduardoandradej/python-do-raciocinio-a-execucao.git
cd python-do-raciocinio-a-execucao
```

> **Sem internet ou sem Git?** Baixe o ZIP pelo botão **Code → Download ZIP** no GitHub, copie-o para o Ubuntu e extraia com `unzip`. Uma cópia em ZIP **não tem histórico Git**, então `git status` e `git diff` não funcionam nela. Para recuperar essas funções numa cópia extraída de ZIP, execute `git init -b main`, `git add .` e `git commit -m "versão inicial"`, depois de configurar `git config user.name` e `git config user.email`. Não faça isso numa cópia já clonada.

## 4 · Verificar

```bash
bash ambiente/verificar_ambiente.sh
bash ambiente/testar_exemplos.sh
```

<details>
<summary>👀 Resultado esperado (as versões variam)</summary>

```text
== Verificando o ambiente da aula ==
[OK]    executando dentro do WSL
[OK]    python3 encontrado: Python 3.x.x
[OK]    git encontrado: git version 2.x.x
[OK]    nano encontrado:  GNU nano, versão x.x
[OK]    Python 3.10 ou superior
== Executando o primeiro programa ==
Bem-vindos ao universo da programação!
Dados, tecnologia e inteligência.
== Ambiente pronto para a aula ==
```

</details>

## 5 · Editar arquivos durante a aula

```bash
nano 05-logica-e-condicionais/01_saindo_de_casa.py
```

Salve com `Ctrl+O` e `Enter`, e saia com `Ctrl+X`. Execute de novo e veja a diferença com `git diff`. Para desfazer: `git restore <arquivo>`.

> 💡 **Opcional:** o VS Code com a extensão *WSL* permite editar os arquivos do Ubuntu numa janela gráfica (`code .` dentro da pasta). Não é necessário para a aula.

## 6 · Publicar a sua própria cópia no GitHub (opcional)

Não é necessário para acompanhar a aula. Se quiser manter uma cópia própria:

1. Crie um repositório **vazio** no GitHub, com a visibilidade adequada.
2. Revise o conteúdo: sem dados reais, sem credenciais.
3. Na pasta local: `git remote set-url origin URL_DO_SEU_REPOSITORIO`, onde `URL_DO_SEU_REPOSITORIO` é o endereço do repositório que você criou.
4. `git push -u origin main`, sem `--force`.

Lembre-se: `instrutor/` e `exercicios/gabaritos/` ficam visíveis para quem tiver acesso ao repositório.

---

[← 02 Ambiente de execução](../02-ambiente-de-execucao/README.md) · [🏠 Início](../README.md)
