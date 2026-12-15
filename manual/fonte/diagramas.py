# Gera os diagramas SVG do manual (estilo sóbrio: traço preto, uma cor de destaque).
# Uso: python3 manual/fonte/diagramas.py
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, "diagramas")
os.makedirs(SAIDA, exist_ok=True)

TINTA = "#1a1a1a"
CINZA = "#6b6b6b"
FUNDO = "#f4f4f2"
LINHA = "#c9c9c4"
AZUL = "#1f4e8c"
FONTE = "Inter, Carlito, Arial, sans-serif"


def svg(nome, w, h, corpo, titulo, desc):
    s = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="{FONTE}" role="img" aria-labelledby="t d">
<title id="t">{titulo}</title>
<desc id="d">{desc}</desc>
<defs>
<marker id="seta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{TINTA}"/></marker>
<marker id="setaz" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{AZUL}"/></marker>
</defs>
<rect width="{w}" height="{h}" fill="#ffffff"/>
{corpo}
</svg>'''
    open(os.path.join(SAIDA, nome), "w", encoding="utf-8").write(s)


def caixa(x, y, w, h, titulo="", sub="", fundo=FUNDO, borda=TINTA, tam=15, tsub=12, peso=700, r=6):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fundo}" stroke="{borda}" stroke-width="1.4"/>'
    linhas = sub.split("|") if sub else []
    total = (tam + 6 if titulo else 0) + len(linhas) * (tsub + 4)
    ty = y + h / 2 - total / 2 + tam
    if titulo:
        s += f'<text x="{x + w / 2}" y="{ty}" text-anchor="middle" font-size="{tam}" font-weight="{peso}" fill="{TINTA}">{titulo}</text>'
        ty += 6 + tsub
    for l in linhas:
        s += f'<text x="{x + w / 2}" y="{ty}" text-anchor="middle" font-size="{tsub}" fill="{CINZA}">{l}</text>'
        ty += tsub + 4
    return s


def num(cx, cy, n, r=13, cor=TINTA):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{cor}"/>'
            f'<text x="{cx}" y="{cy + 4.5}" text-anchor="middle" font-size="{r + 0}" font-weight="700" fill="#fff">{n}</text>')


def seta(x1, y1, x2, y2, cor=TINTA, tr=1.6, rot="", tracejado=False):
    m = "setaz" if cor == AZUL else "seta"
    d = ' stroke-dasharray="5 4"' if tracejado else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{cor}" stroke-width="{tr}" marker-end="url(#{m})"{d}/>'


def texto(x, y, t, tam=12, cor=TINTA, anc="middle", peso=400, it=False):
    st = ' font-style="italic"' if it else ""
    return f'<text x="{x}" y="{y}" text-anchor="{anc}" font-size="{tam}" font-weight="{peso}" fill="{cor}"{st}>{t}</text>'


# 1. Fluxo completo ------------------------------------------------------------
def fluxo():
    passos = [
        ("Ter a ideia", "Defina o problema, quem usa e o resultado esperado."),
        ("Criar a conta e o repositório", "No GitHub (ou GitLab), público ou privado."),
        ("Clonar no VS Code", "Trazer a cópia de trabalho para o computador."),
        ("Abrir o Claude Code na pasta", "O assistente passa a enxergar os arquivos do projeto."),
        ("Pedir a estrutura com um prompt", "Objetivo, contexto, entrega, limites e validação."),
        ("Executar e testar", "Rodar o programa e conferir a saída."),
        ("Revisar e registrar (commit)", "Ver as diferenças e gravar uma versão com mensagem."),
        ("Enviar para a nuvem (push)", "Atualizar o repositório remoto."),
        ("Sincronizar (pull) e continuar", "Trazer as mudanças de outras pessoas e evoluir."),
    ]
    c = ""
    y0, dy = 20, 66
    for i, (t, s) in enumerate(passos):
        y = y0 + i * dy
        c += f'<rect x="10" y="{y}" width="430" height="52" rx="6" fill="#fff" stroke="{LINHA}" stroke-width="1.2"/>'
        c += num(38, y + 26, i + 1, 14, AZUL if i in (4,) else TINTA)
        c += texto(62, y + 22, t, 14.5, TINTA, "start", 700)
        c += texto(62, y + 40, s, 11.5, CINZA, "start")
        if i < len(passos) - 1:
            c += seta(38, y + 52, 38, y + dy - 1)
    # relação entre as ferramentas
    x = 480
    c += f'<rect x="{x}" y="20" width="300" height="580" rx="8" fill="{FUNDO}" stroke="{LINHA}"/>'
    c += texto(x + 150, 46, "Relação entre as ferramentas", 14, TINTA, "middle", 700)
    c += caixa(x + 30, 66, 240, 92, "Nuvem: GitHub / GitLab", "repositório remoto|guarda o histórico e permite|colaborar", "#ffffff")
    c += caixa(x + 30, 300, 240, 120, "Seu computador", "VS Code (editor)|Git (versões) · Python|pasta do projeto", "#ffffff")
    c += caixa(x + 30, 494, 240, 86, "Claude Code (no VS Code)", "lê e edita arquivos da pasta|com a sua permissão", "#ffffff", AZUL)
    c += seta(x + 95, 160, x + 95, 297)
    c += texto(x + 90, 235, "clone / pull", 12, TINTA, "end", 600)
    c += seta(x + 205, 298, x + 205, 162)
    c += texto(x + 212, 235, "push", 12, TINTA, "start", 600)
    c += seta(x + 150, 492, x + 150, 423, AZUL)
    c += seta(x + 160, 423, x + 160, 492, AZUL)
    c += texto(x + 172, 462, "propõe e edita", 11.5, AZUL, "start", 600)
    svg("fluxo-completo.svg", 790, 620, c, "Fluxo completo: da ideia ao projeto atualizado na nuvem",
        "Nove passos, da ideia ao pull, e a relação entre a nuvem (GitHub ou GitLab), o computador com VS Code e Git, e o Claude Code, que propõe e edita arquivos com permissão.")


# 2. Mapa: computador x nuvem -------------------------------------------------
def mapa():
    c = ""
    c += f'<rect x="10" y="10" width="470" height="380" rx="8" fill="{FUNDO}" stroke="{TINTA}" stroke-width="1.4"/>'
    c += texto(30, 38, "SEU COMPUTADOR (local)", 13, TINTA, "start", 700)
    c += caixa(30, 56, 200, 70, "VS Code", "editor: a bancada de trabalho", "#fff")
    c += caixa(260, 56, 200, 70, "Python", "executa os programas .py", "#fff")
    c += caixa(30, 146, 200, 70, "Git", "registra as versões", "#fff")
    c += caixa(260, 146, 200, 70, "Git Bash", "terminal que vem com o Git|para Windows", "#fff")
    c += caixa(30, 236, 430, 70, "Pasta do projeto (repositório local)", "seus arquivos + a pasta oculta .git com o histórico", "#fff")
    c += caixa(30, 318, 430, 56, "Claude Code (extensão no VS Code)", "assistente que lê e edita a pasta aberta", "#fff", AZUL, 14, 11.5)
    c += seta(130, 216, 130, 234)
    c += f'<rect x="560" y="10" width="290" height="380" rx="8" fill="#fff" stroke="{TINTA}" stroke-width="1.4" stroke-dasharray="6 4"/>'
    c += texto(580, 38, "NUVEM (remoto)", 13, TINTA, "start", 700)
    c += caixa(580, 66, 250, 120, "GitHub", "hospeda repositórios Git|público ou privado|pull requests, colaboração", "#fff")
    c += caixa(580, 220, 250, 120, "GitLab", "alternativa ao GitHub|privado, interno ou público|merge requests, CI/CD", "#fff")
    c += seta(578, 250, 464, 250)
    c += texto(520, 242, "clone / pull", 11.5, TINTA, "middle", 600)
    c += seta(464, 282, 578, 282)
    c += texto(520, 300, "push", 11.5, TINTA, "middle", 600)
    svg("mapa-ferramentas.svg", 860, 400, c, "O que fica no computador e o que fica na nuvem",
        "No computador: VS Code, Python, Git, Git Bash, a pasta do projeto com o histórico e a extensão Claude Code. Na nuvem: GitHub ou GitLab. Clone e pull trazem da nuvem; push envia.")


# 3. Versionamento -----------------------------------------------------------
def versoes():
    c = ""
    c += f'<line x1="40" y1="110" x2="820" y2="110" stroke="{TINTA}" stroke-width="2"/>'
    msgs = [("a1f3", "Cria o README"), ("b7c2", "Adiciona main.py"), ("c9d4", "Conta por categoria"),
            ("d2e8", "Corrige o total"), ("e5f1", "Atualiza instruções")]
    for i, (h, m) in enumerate(msgs):
        x = 80 + i * 175
        c += f'<circle cx="{x}" cy="110" r="16" fill="#fff" stroke="{TINTA}" stroke-width="2"/>'
        c += texto(x, 115, str(i + 1), 13, TINTA, "middle", 700)
        c += texto(x, 72, m, 12.5, TINTA, "middle", 600)
        c += texto(x, 90, f"commit {h}", 11, CINZA, "middle")
        c += texto(x, 150, ["seg 09:10", "seg 10:02", "ter 14:30", "ter 15:05", "qua 08:40"][i], 11, CINZA)
    c += seta(800, 110, 838, 110)
    c += texto(780, 172, "↑ versão atual (HEAD)", 12, TINTA, "middle", 700)
    c += f'<path d="M 430 180 Q 300 230 100 180" fill="none" stroke="{AZUL}" stroke-width="1.6" stroke-dasharray="5 4" marker-end="url(#setaz)"/>'
    c += texto(265, 236, "é possível voltar a qualquer versão registrada", 12, AZUL, "middle", 600)
    svg("versionamento.svg", 860, 250, c, "Versionamento: uma linha do tempo de commits",
        "Cinco commits em sequência, cada um com mensagem, identificador e data; a versão atual é a mais recente, e é possível voltar a qualquer versão registrada.")


# 4. Quatro lugares -----------------------------------------------------------
def estados():
    c = ""
    itens = [("Pasta de trabalho", "Salvar (Ctrl+S)|grava no disco"), ("Preparação (stage)", "botão +|escolhe o que vai"),
             ("Histórico local", "Commit|cria uma versão"), ("Repositório remoto", "Push|envia ao GitHub")]
    for i, (t, s) in enumerate(itens):
        x = 10 + i * 215
        c += caixa(x, 46, 185, 96, t, s, "#fff" if i < 3 else FUNDO, TINTA, 14, 12)
        c += num(x + 20, 46, i + 1, 13)
        if i < 3:
            c += seta(x + 187, 94, x + 213, 94)
    c += f'<rect x="4" y="6" width="622" height="156" rx="8" fill="none" stroke="{LINHA}" stroke-dasharray="5 4"/>'
    c += texto(14, 24, "no seu computador", 11.5, CINZA, "start", 600)
    c += texto(747, 34, "na nuvem", 11.5, CINZA, "middle", 600)
    c += f'<path d="M 740 144 Q 740 200 420 200 Q 110 200 100 146" fill="none" stroke="{AZUL}" stroke-width="1.6" marker-end="url(#setaz)"/>'
    c += texto(420, 220, "Pull: traz para a pasta as mudanças que estão no remoto", 12, AZUL, "middle", 600)
    svg("salvar-nao-e-publicar.svg", 870, 235, c, "Salvar não é publicar: os quatro lugares de um arquivo",
        "Pasta de trabalho (salvar), preparação (stage com o botão +), histórico local (commit) e repositório remoto (push). O pull traz as mudanças do remoto para a pasta.")


# 5. Público x privado ---------------------------------------------------------
def visibilidade():
    c = ""
    c += caixa(10, 10, 400, 130, "", "", "#fff")
    c += texto(30, 40, "Público (Public)", 16, TINTA, "start", 700)
    for k, l in enumerate(["Qualquer pessoa na internet pode ver e clonar.", "Histórico completo visível (inclusive o antigo).",
                           "Bom para material que se deseja divulgar."]):
        c += texto(30, 68 + k * 22, "• " + l, 12.5, TINTA, "start")
    c += caixa(440, 10, 400, 130, "", "", "#fff", AZUL)
    c += texto(460, 40, "Privado (Private)", 16, AZUL, "start", 700)
    for k, l in enumerate(["Só você e quem você convidar.", "Recomendado enquanto se aprende.",
                           "Não autoriza guardar dados reais ou sigilosos."]):
        c += texto(460, 68 + k * 22, "• " + l, 12.5, TINTA, "start")
    c += texto(10, 182, "Mudar depois (no GitHub):", 13.5, TINTA, "start", 700)
    et = ["Settings", "General", "Danger Zone", "Change visibility", "Confirmar"]
    for i, e in enumerate(et):
        x = 10 + i * 168
        c += caixa(x, 196, 148, 48, e, "", FUNDO, TINTA, 13)
        c += num(x + 14, 196, i + 1, 11)
        if i < len(et) - 1:
            c += seta(x + 150, 220, x + 166, 220)
    svg("publico-privado.svg", 850, 256, c, "Repositório público ou privado, e como mudar depois",
        "Público: qualquer pessoa vê. Privado: só pessoas autorizadas. Para mudar: Settings, General, Danger Zone, Change visibility e confirmar.")


# 6. Branches --------------------------------------------------------------------
def branches():
    c = ""
    c += texto(20, 52, "main", 14, TINTA, "start", 700)
    c += texto(20, 160, "melhoria/total", 14, AZUL, "start", 700)
    c += f'<line x1="130" y1="48" x2="830" y2="48" stroke="{TINTA}" stroke-width="2"/>'
    for x, l in [(160, "A"), (290, "B"), (500, "C"), (790, "M")]:
        c += f'<circle cx="{x}" cy="48" r="15" fill="{TINTA}"/>' + texto(x, 53, l, 13, "#fff", "middle", 700)
    c += f'<path d="M 290 48 Q 330 156 400 156" fill="none" stroke="{AZUL}" stroke-width="2"/>'
    c += f'<line x1="400" y1="156" x2="640" y2="156" stroke="{AZUL}" stroke-width="2"/>'
    c += f'<path d="M 640 156 Q 740 156 778 60" fill="none" stroke="{AZUL}" stroke-width="2" marker-end="url(#setaz)"/>'
    for x, l in [(420, "E"), (620, "F")]:
        c += f'<circle cx="{x}" cy="156" r="15" fill="{AZUL}"/>' + texto(x, 161, l, 13, "#fff", "middle", 700)
    c += texto(250, 120, "1. criar a branch", 12, AZUL, "end", 600)
    c += texto(520, 186, "2. commits na branch", 12, AZUL, "middle", 600)
    c += texto(668, 112, "3. pull request", 12, AZUL, "end", 600)
    c += texto(812, 84, "4. merge", 12, TINTA, "start", 600)
    c += texto(430, 222, "A main continua estável enquanto a melhoria é feita e revisada na branch.", 12.5, CINZA)
    svg("branches.svg", 880, 236, c, "Branch, pull request e merge",
        "A linha main segue com os commits A, B e C. A partir de B, a branch melhoria/total recebe os commits E e F. Um pull request propõe a integração, e o merge cria o ponto M na main.")


# 7. Anatomia do prompt ----------------------------------------------------------
def prompt():
    c = ""
    partes = [("Objetivo", "o que resolver"), ("Contexto", "para quem, nível|e restrições"), ("Entrega", "arquivos e|estrutura"),
              ("Limites", "o que não fazer"), ("Validação", "como conferir|o resultado")]
    for i, (t, s) in enumerate(partes):
        x = 10 + i * 168
        c += caixa(x, 20, 148, 92, t, s, "#fff", AZUL if i == 3 else TINTA, 15, 12)
        c += num(x + 16, 20, i + 1, 12)
        if i < len(partes) - 1:
            c += seta(x + 150, 66, x + 166, 66)
    c += texto(425, 140, "Um pedido vago (\"faça um sistema\") gera um resultado vago. Cada parte responde a uma pergunta.", 12.5, CINZA)
    svg("anatomia-prompt.svg", 850, 152, c, "Anatomia de um bom prompt",
        "Cinco partes: objetivo, contexto, entrega, limites e validação.")


# 8. Níveis de automação -----------------------------------------------------------
def automacao():
    niveis = [
        ("Você salva e registra tudo", "Ctrl+S, botão +, Commit, Push"),
        ("Auto Save", "File > Auto Save: o VS Code grava no disco sozinho"),
        ("Claude edita a pasta", "modo Manual ou Plan: você aprova cada edição"),
        ("Claude prepara o commit", "testa, mostra as diferenças e propõe a mensagem"),
        ("Regras de permissão", "commit liberado; push sempre pergunta (.claude/settings.json)"),
        ("Claude na nuvem", "claude.ai/code trabalha no GitHub em uma branch e abre PR"),
    ]
    c = ""
    for i, (t, s) in enumerate(niveis):
        x = 10 + i * 30
        y = 230 - i * 40
        w = 640
        c += f'<rect x="{x}" y="{y}" width="{w}" height="34" rx="5" fill="{"#fff" if i < 4 else FUNDO}" stroke="{AZUL if i >= 4 else TINTA}" stroke-width="1.3"/>'
        c += num(x + 18, y + 17, i, 11, AZUL if i >= 4 else TINTA)
        c += texto(x + 38, y + 22, t, 13, TINTA, "start", 700)
        c += texto(x + 215, y + 22, s, 11.5, CINZA, "start")
    c += seta(880, 260, 880, 30, TINTA, 1.6)
    c += texto(870, 190, "mais automação,", 11.5, TINTA, "end", 600)
    c += texto(870, 206, "mais responsabilidade", 11.5, TINTA, "end", 600)
    c += texto(870, 222, "na revisão", 11.5, TINTA, "end", 600)
    svg("niveis-automacao.svg", 900, 272, c, "Níveis de automação para salvar e atualizar o código",
        "Do nível 0, em que você faz tudo, ao nível 5, em que o Claude na nuvem trabalha no GitHub. Quanto mais automação, mais importante é revisar.")


# 9. Rotina diária ------------------------------------------------------------------
def rotina():
    import math
    etapas = ["Abrir a pasta", "Conferir a branch", "Pull", "Pedir a mudança", "Executar e testar", "Revisar diferenças",
              "Commit", "Push"]
    cx, cy, R = 300, 210, 150
    c = f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{LINHA}" stroke-width="2" stroke-dasharray="4 5"/>'
    c += texto(cx, cy - 4, "Rotina de", 15, TINTA, "middle", 700) + texto(cx, cy + 16, "cada sessão", 15, TINTA, "middle", 700)
    for i, e in enumerate(etapas):
        a = -math.pi / 2 + i * 2 * math.pi / len(etapas)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        c += num(x, y, i + 1, 15, AZUL if e in ("Pull", "Push") else TINTA)
        ax = "start" if math.cos(a) > 0.2 else ("end" if math.cos(a) < -0.2 else "middle")
        dx = 24 if ax == "start" else (-24 if ax == "end" else 0)
        dy = 5 if ax != "middle" else (-24 if math.sin(a) < 0 else 36)
        c += texto(x + dx, y + dy, e, 13, TINTA, ax, 600)
    svg("rotina.svg", 600, 410, c, "Rotina de cada sessão de trabalho",
        "Oito etapas em ciclo: abrir a pasta, conferir a branch, pull, pedir a mudança, executar e testar, revisar diferenças, commit e push.")


# 10. Estrutura do repositório -------------------------------------------------------
def estrutura():
    linhas = [("laboratorio-python-ia/", 0, "pasta do projeto (repositório)"),
              (".git/", 1, "histórico do Git (oculta; não edite)"),
              (".gitignore", 1, "o que o Git deve ignorar (.venv, __pycache__, .env)"),
              ("README.md", 1, "o que é o projeto e como executar"),
              ("CLAUDE.md", 1, "instruções permanentes para o Claude"),
              ("main.py", 1, "o programa"),
              ("dados/", 1, "dados de exemplo, sempre fictícios"),
              ("documentos_exemplo.py", 2, "lista de registros inventados"),
              (".claude/", 1, "configurações do Claude Code"),
              ("settings.json", 2, "regras de permissão do projeto")]
    c = f'<rect x="10" y="10" width="760" height="{30 + len(linhas) * 30}" rx="8" fill="{FUNDO}" stroke="{LINHA}"/>'
    for i, (n, nv, d) in enumerate(linhas):
        y = 40 + i * 30
        x = 30 + nv * 26
        if nv:
            c += f'<path d="M {x - 16} {y - 22} L {x - 16} {y - 5} L {x - 4} {y - 5}" fill="none" stroke="{CINZA}" stroke-width="1"/>'
        c += f'<text x="{x}" y="{y}" font-family="JetBrains Mono, DejaVu Sans Mono, monospace" font-size="13" font-weight="{700 if n.endswith("/") else 400}" fill="{TINTA}">{n}</text>'
        c += texto(360, y, d, 12, CINZA, "start")
    svg("estrutura-repositorio.svg", 780, 50 + len(linhas) * 30, c, "Estrutura sugerida do repositório de estudo",
        "Pasta laboratorio-python-ia com .git, .gitignore, README.md, CLAUDE.md, main.py, a pasta dados com dados fictícios e a pasta .claude com settings.json.")


# 11. Painel do Claude Code (esquema autoral) ----------------------------------------------
def painel_claude():
    c = f'<rect x="10" y="10" width="820" height="400" rx="8" fill="#fff" stroke="{TINTA}" stroke-width="1.4"/>'
    c += f'<rect x="10" y="10" width="820" height="30" rx="8" fill="{FUNDO}" stroke="{TINTA}" stroke-width="1.4"/>'
    c += texto(30, 30, "File   Edit   Selection   View   …", 12, TINTA, "start")
    c += f'<rect x="10" y="40" width="44" height="340" fill="{FUNDO}" stroke="{LINHA}"/>'
    for k in range(5):
        c += f'<rect x="21" y="{56 + k * 40}" width="22" height="22" rx="4" fill="#fff" stroke="{CINZA}"/>'
    c += f'<rect x="21" y="256" width="22" height="22" rx="4" fill="#fff" stroke="{AZUL}" stroke-width="2"/>' + texto(32, 272, "✳", 14, AZUL)
    c += f'<rect x="54" y="40" width="170" height="340" fill="#fff" stroke="{LINHA}"/>'
    c += texto(66, 62, "EXPLORER", 11, CINZA, "start", 700)
    for k, f in enumerate(["laboratorio-python-ia", "  README.md", "  main.py", "  .gitignore"]):
        c += texto(66, 88 + k * 22, f, 12, TINTA, "start", 700 if k == 0 else 400)
    c += f'<rect x="224" y="40" width="330" height="340" fill="#fff" stroke="{LINHA}"/>'
    c += texto(240, 62, "main.py", 12, TINTA, "start", 700)
    c += f'<rect x="520" y="48" width="22" height="22" rx="4" fill="#fff" stroke="{AZUL}" stroke-width="2"/>' + texto(531, 64, "✳", 14, AZUL)
    for k in range(7):
        c += f'<rect x="240" y="{84 + k * 20}" width="{[180, 240, 140, 260, 200, 120, 220][k]}" height="8" rx="3" fill="{FUNDO}"/>'
    c += f'<rect x="554" y="40" width="276" height="340" fill="{FUNDO}" stroke="{LINHA}"/>'
    c += texto(570, 62, "Chat do Claude Code", 12, TINTA, "start", 700)
    c += f'<rect x="570" y="76" width="244" height="44" rx="6" fill="#fff" stroke="{LINHA}"/>' + texto(580, 103, "Você: crie a estrutura do projeto…", 11, TINTA, "start")
    c += f'<rect x="570" y="130" width="244" height="120" rx="6" fill="#fff" stroke="{LINHA}"/>' + texto(580, 152, "Claude: plano proposto…", 11, TINTA, "start")
    c += f'<rect x="570" y="270" width="244" height="96" rx="6" fill="#fff" stroke="{TINTA}"/>'
    c += texto(582, 292, "Caixa de prompt", 11.5, CINZA, "start")
    c += texto(582, 352, "+    /    Modelo", 11.5, TINTA, "start")
    c += f'<rect x="716" y="338" width="62" height="20" rx="10" fill="#fff" stroke="{AZUL}" stroke-width="1.5"/>' + texto(747, 352, "Manual", 11, AZUL, "middle", 700)
    c += texto(796, 352, "➤", 13, TINTA)
    c += f'<rect x="10" y="380" width="820" height="30" fill="{FUNDO}" stroke="{TINTA}" stroke-width="1.4"/>'
    c += texto(26, 400, "main", 11.5, TINTA, "start", 600)
    c += f'<rect x="690" y="385" width="120" height="20" rx="4" fill="#fff" stroke="{AZUL}"/>' + texto(750, 399, "Claude Code", 11, AZUL, "middle", 600)
    for n, x, y in [(1, 66, 266), (2, 555, 58), (3, 812, 58), (4, 800, 288), (5, 747, 326), (6, 104, 396), (7, 676, 396)]:
        c += num(x, y, n, 11, "#c0392b")
    svg("painel-claude-code.svg", 840, 420, c, "Esquema do VS Code com o painel do Claude Code",
        "Esquema autoral. 1: ícone do Claude na barra de atividades, que abre a lista de sessões. 2: ícone do Claude no editor, que abre o chat. 3: painel de chat. 4: caixa de prompt. 5: seletor do modo de permissão. 6: branch atual na barra de status. 7: atalho Claude Code na barra de status.")


for f in (fluxo, mapa, versoes, estados, visibilidade, branches, prompt, automacao, rotina, estrutura, painel_claude):
    f()
print("diagramas gerados em", SAIDA)
