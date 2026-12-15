# Pequena "linguagem" para montar notebooks .ipynb com padrão visual único.
import json, textwrap
from infra import INFRA

REPO = "https://github.com/eduardoandradej/python-do-raciocinio-a-execucao"
COLAB = "https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/"

def _src(t):
    t = textwrap.dedent(t).strip("\n")
    linhas = t.split("\n")
    return [l + "\n" for l in linhas[:-1]] + [linhas[-1]]

class NB:
    def __init__(self, titulo, subtitulo, selo="🧪 Laboratório virtual", refs=(), voltar=None):
        self.cells = []
        self.pagina = []      # trechos (markdown ou código) exportados para a página do GitHub
        refs_md = " · ".join(f"[{n}]({REPO}/tree/main/{p})" for n, p in refs)
        capa = f"""
        <div align="center">

        # {titulo}

        **{subtitulo}**

        `{selo}` · `Python: Do Raciocínio à Execução` · `dados 100% fictícios`

        </div>

        > Material **complementar, independente e não oficial**, de uso educacional. Não substitui atividades acadêmicas nem protocolos institucionais.
        """
        capa = textwrap.dedent(capa)
        if refs:
            capa += f"\n> 📚 **No GitHub (sala de aula):** {refs_md}\n"
        self.md(capa)
        self.md("""
        | 👀 **Acompanhar** | 🧪 **Experimentar** | 🛠️ **Construir** |
        |---|---|---|
        | ler, **prever** e executar o código pronto | mudar valores nos **formulários** e observar | completar uma célula e **verificar** |

        **Como usar:** execute as células **em ordem**, com ▶️ ou `Ctrl+Enter`. Primeiro a célula 🔧 abaixo. Para guardar suas alterações: **Arquivo → Salvar uma cópia no Drive**.
        Ciclo em todo código: **Prever → Executar → Observar → Explicar → Modificar.** O sumário fica no ícone ☰ à esquerda do Colab.
        """)
        self.code(INFRA, form=True)

    def md(self, t):
        self.cells.append({"cell_type": "markdown", "metadata": {}, "source": _src(t)})

    def code(self, t, form=False, erro=False, pagina=False):
        if pagina:
            self.pagina.append(("code", textwrap.dedent(t).strip()))
        meta = {}
        if form:
            meta["cellView"] = "form"
        if erro:
            meta["tags"] = ["raises-exception"]
        self.cells.append({"cell_type": "code", "metadata": meta, "execution_count": None,
                           "outputs": [], "source": _src(t)})
        if pagina and getattr(self, "aprenda_de", None):
            titulo, texto = self.aprenda_de(len(self.pagina) - 1)
            self.md(f"<details><summary><b>📘 Aprenda sobre: {titulo}</b> (o que cada parte do código representa)</summary>\n\n{texto}\n\n</details>")
            from comentar import comentar
            from guia import bloco_comentado
            self.md(bloco_comentado(comentar(self.pagina[-1][1])))

    # ---- atalhos pedagógicos ----
    def secao(self, titulo, texto=""):
        self.md(f"---\n\n## {titulo}\n\n{textwrap.dedent(texto).strip()}")

    def visual(self, t, titulo="Representação visual"):
        self.code(f"#@title 🔧 {titulo} (infraestrutura: só desenha) {{ display-mode: \"form\" }}\n" + textwrap.dedent(t).strip(), form=True)

    def previsao(self, pergunta, esperado_expr, explicacao="", tipo="string"):
        self.md(f"#### 🔮 Previsão\n\n{pergunta}\n\nEscreva a resposta no formulário abaixo **antes** de executar o código. Depois execute o código e, em seguida, o formulário.")
        self._prev = (esperado_expr, explicacao, tipo)

    def conferencia(self):
        esperado_expr, explicacao, tipo = self._prev
        exp = explicacao.replace('"', "'")
        self.code(f'''#@title 🔮 Sua previsão {{ display-mode: "form" }}
resposta = "" #@param {{type:"string"}}
try:
    conferir(resposta, {esperado_expr}, "{exp}")
except NameError:
    print("Execute primeiro a célula de código acima e depois esta.")''', form=True)

    def construir(self, enunciado, esqueleto, esperado_expr, dica=""):
        self.md(f"#### 🛠️ Construir\n\n{textwrap.dedent(enunciado).strip()}\n\nComplete a célula abaixo e execute. Depois execute a verificação. O gabarito fica em um arquivo separado.")
        self.code(esqueleto)
        d = dica.replace('"', "'")
        self.code(f'''#@title ✅ Verificar a construção {{ display-mode: "form" }}
try:
    conferir_construcao(resultado, {esperado_expr}, "{d}")
except NameError:
    print("Execute primeiro a célula de construção acima.")''', form=True)

    def salvar(self, caminho):
        nb = {"cells": self.cells, "metadata": {"colab": {"provenance": [], "toc_visible": True},
              "kernelspec": {"display_name": "Python 3", "name": "python3"},
              "language_info": {"name": "python"}}, "nbformat": 4, "nbformat_minor": 0}
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(nb, f, ensure_ascii=False, indent=1)
            f.write("\n")
