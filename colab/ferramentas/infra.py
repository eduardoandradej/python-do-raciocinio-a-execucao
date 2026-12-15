# Fonte da célula "Infraestrutura didática" repetida em cada notebook.
# Ela só desenha visualizações (cartões, tabelas, gráficos). O conteúdo de Python
# que está sendo ensinado fica nas outras células, sem depender destas funções.
INFRA = r'''#@title 🔧 Infraestrutura didática — execute esta célula primeiro { display-mode: "form" }
# Esta célula NÃO é conteúdo da aula: ela apenas prepara as ilustrações
# (cartões, tabelas, linhas do tempo e gráficos). Não é preciso lê-la.
import html as _h
from IPython.display import HTML, display

_AZUL, _AZUL2, _VERDE, _AMARELO, _CINZA, _VERMELHO = "#0F2A4A", "#2F5D8A", "#1F7A4C", "#F2B705", "#64748B", "#B91C1C"
_CSS = """<style>
.lab{font-family:Arial,Helvetica,sans-serif;color:#0F172A;background:#FFFFFF;padding:10px;border-radius:12px;border:1px solid #CBD5E1;margin:4px 0}
.lab h4{margin:0 0 8px 0;color:#0F2A4A;font-size:15px}
.lab .cx{display:inline-block;margin:4px;padding:8px 12px;border-radius:10px;border:2px solid #2F5D8A;background:#F8FAFC;vertical-align:top;min-width:96px;text-align:center}
.lab .nm{font-size:12px;color:#475569;font-weight:bold}
.lab .vl{font-family:monospace;font-size:16px;font-weight:bold;margin:4px 0;color:#0F172A}
.lab .tp{display:inline-block;font-size:11px;color:#fff;border-radius:8px;padding:1px 8px}
.lab table{border-collapse:collapse;font-size:13px}
.lab th{background:#0F2A4A;color:#fff;padding:5px 10px;text-align:left}
.lab td{border-bottom:1px solid #E2E8F0;padding:4px 10px;font-family:monospace;color:#0F172A}
.lab tr.hl td{background:#FEF3C7}
.lab .cel{display:inline-block;margin:2px;text-align:center;vertical-align:top}
.lab .cel .bx{border:2px solid #2F5D8A;background:#E8EEF6;border-radius:6px;padding:8px 10px;font-family:monospace;font-weight:bold;min-width:60px;color:#0F172A}
.lab .cel .ix{font-size:12px;color:#fff;background:#0F2A4A;border-radius:8px;padding:0 6px;display:inline-block;margin-top:3px}
.lab .cel .ixn{font-size:11px;color:#fff;background:#94A3B8;border-radius:8px;padding:0 6px;display:inline-block;margin-top:2px}
.lab .ok{border-left:6px solid #1F7A4C;background:#E8F5EE;padding:8px 12px;border-radius:6px}
.lab .no{border-left:6px solid #F2B705;background:#FFF8E1;padding:8px 12px;border-radius:6px}
.lab .tl{border-left:4px solid #2F5D8A;margin-left:60px;padding-left:14px}
.lab .ev{position:relative;margin:6px 0}
.lab .ev .hr{position:absolute;left:-80px;width:60px;text-align:right;font-family:monospace;font-weight:bold;color:#0F2A4A}
.lab .tag{display:inline-block;font-size:11px;border-radius:8px;padding:1px 8px;color:#fff;margin-right:6px}
.lab .flx{display:inline-block;margin:4px;padding:10px 14px;border-radius:10px;color:#fff;font-weight:bold;vertical-align:middle}
.lab .seta{display:inline-block;font-size:20px;color:#C99400;vertical-align:middle}
</style>"""
_COR_TIPO = {"int": "#2F5D8A", "float": "#7C3AED", "str": "#1F7A4C", "bool": "#C2410C",
             "list": "#0F766E", "tuple": "#A16207", "dict": "#15803D", "NoneType": "#64748B"}

def _tipo(v):
    n = type(v).__name__
    return f'<span class="tp" style="background:{_COR_TIPO.get(n, _CINZA)}">{n}</span>'

def _mostrar(corpo, titulo=None):
    t = f"<h4>{_h.escape(titulo)}</h4>" if titulo else ""
    display(HTML(_CSS + f'<div class="lab">{t}{corpo}</div>'))

def ver_variaveis(titulo=None, **variaveis):
    """Cartões nome → valor → tipo."""
    corpo = "".join(f'<div class="cx"><div class="nm">{_h.escape(n)}</div>'
                    f'<div class="vl">{_h.escape(repr(v))}</div>{_tipo(v)}</div>' for n, v in variaveis.items())
    _mostrar(corpo, titulo)

def ver_lista(lista, nome="lista", destaque=None):
    """Lista como fileira de posições numeradas (índices positivos e negativos)."""
    n = len(lista)
    cels = ""
    for i, v in enumerate(lista):
        cor = "background:#FEF3C7;border-color:#C99400" if destaque is not None and i == destaque % max(n, 1) else ""
        cels += (f'<div class="cel"><div class="bx" style="{cor}">{_h.escape(repr(v))}</div>'
                 f'<div class="ix">{i}</div><br><div class="ixn">{i - n}</div></div>')
    if n == 0:
        cels = '<i style="color:#64748B">[ ] lista vazia</i>'
    _mostrar(cels, f"{nome} · {n} elemento(s) · índices 0 a {n - 1}" if n else f"{nome} · vazia")

def ver_tupla(tupla, nomes=None, nome="registro"):
    """Tupla como registro fixo (🔒 não pode ser alterada)."""
    nomes = nomes or [str(i) for i in range(len(tupla))]
    cels = "".join(f'<div class="cel"><div class="nm">{_h.escape(str(nomes[i]))}</div>'
                   f'<div class="bx" style="background:#FFF8E1;border-color:#C99400">{_h.escape(repr(v))}</div>'
                   f'<div class="ix">{i}</div></div>' for i, v in enumerate(tupla))
    _mostrar(cels, f"🔒 {nome} (tupla: ordem fixa, não muda)")

def ver_dicionario(d, nome="ficha", destaque=None):
    """Dicionário como ficha: chave → valor (e o tipo do valor)."""
    linhas = "".join(f'<tr class="{"hl" if k == destaque else ""}"><td><b style="color:#1F7A4C">{_h.escape(repr(k))}</b></td>'
                     f'<td>→</td><td>{_h.escape(repr(v))}</td><td>{_tipo(v)}</td></tr>' for k, v in d.items())
    _mostrar(f"<table><tr><th>chave</th><th></th><th>valor</th><th>tipo</th></tr>{linhas}</table>",
             f"🗂️ {nome} · {len(d)} chave(s)")

def ver_tabela(cabecalho, linhas, titulo=None, destaque=None):
    """Tabela simples. destaque = índice da linha a realçar."""
    th = "".join(f"<th>{_h.escape(str(c))}</th>" for c in cabecalho)
    tr = ""
    for i, l in enumerate(linhas):
        tr += f'<tr class="{"hl" if i == destaque else ""}">' + "".join(f"<td>{_h.escape(str(c))}</td>" for c in l) + "</tr>"
    _mostrar(f"<table><tr>{th}</tr>{tr}</table>", titulo)

def ver_decisao(pergunta, resultado, se_verdadeiro, se_falso):
    """Mostra qual caminho de um if/else foi seguido."""
    on = "background:#1F7A4C;color:#fff"
    off = "background:#E2E8F0;color:#94A3B8"
    corpo = (f'<div style="text-align:center"><div class="flx" style="background:#0F2A4A">◆ {_h.escape(pergunta)}</div>'
             f'<div style="margin:6px;font-family:monospace">→ resultado: <b>{resultado}</b></div>'
             f'<div class="flx" style="{on if resultado else off}">True: {_h.escape(se_verdadeiro)}</div>'
             f'<div class="flx" style="{off if resultado else on}">False: {_h.escape(se_falso)}</div></div>')
    _mostrar(corpo, "Caminho seguido")

def ver_passos(cabecalho, linhas, titulo="Teste de mesa"):
    """Teste de mesa: uma linha por volta."""
    ver_tabela(cabecalho, linhas, titulo)

def ver_linha_do_tempo(eventos, titulo="Linha do tempo"):
    """eventos: lista de (hora, texto) ou (hora, texto, setor)."""
    cores = {}
    paleta = ["#2F5D8A", "#1F7A4C", "#C2410C", "#7C3AED", "#0F766E", "#A16207", "#15803D", "#B91C1C"]
    itens = ""
    for e in eventos:
        hora, texto = e[0], e[1]
        tag = ""
        if len(e) > 2:
            cor = cores.setdefault(e[2], paleta[len(cores) % len(paleta)])
            tag = f'<span class="tag" style="background:{cor}">{_h.escape(str(e[2]))}</span>'
        itens += f'<div class="ev"><span class="hr">{_h.escape(str(hora))}</span>{tag}{_h.escape(str(texto))}</div>'
    _mostrar(f'<div class="tl">{itens}</div>', titulo)

def ver_fluxo(etapas, titulo=None):
    """Etapas em sequência: entrada → processamento → saída."""
    cores = [_AZUL2, _AZUL, _VERDE, "#7C3AED", "#0F766E"]
    partes = [f'<div class="flx" style="background:{cores[i % len(cores)]}">{_h.escape(e)}</div>' for i, e in enumerate(etapas)]
    _mostrar('<span class="seta"> ➜ </span>'.join(partes), titulo)

def ver_cartao(titulo, campos):
    """Cartão de identificação de um registro fictício."""
    linhas = "".join(f'<tr><td style="color:#475569;font-family:Arial">{_h.escape(str(k))}</td><td><b>{_h.escape(str(v))}</b></td></tr>'
                     for k, v in campos.items())
    _mostrar(f'<div style="border-left:6px solid #0F2A4A;padding-left:10px"><table>{linhas}</table>'
             f'<div style="font-size:11px;color:#64748B;margin-top:4px">Registro fictício · uso educacional</div></div>', "🪪 " + titulo)

def ver_barras(contagem, titulo="", rotulo_x="quantidade"):
    """Gráfico de barras horizontais a partir de um dicionário {categoria: número}."""
    import matplotlib.pyplot as plt
    cats = list(contagem.keys())
    vals = list(contagem.values())
    fig, ax = plt.subplots(figsize=(7, 0.45 * len(cats) + 1.2))
    ax.barh(cats[::-1], vals[::-1], color=_AZUL2)
    for i, v in enumerate(vals[::-1]):
        ax.text(v, i, f" {v}", va="center", fontsize=10)
    ax.set_title(titulo, loc="left", fontsize=12, color=_AZUL)
    ax.set_xlabel(rotulo_x)
    ax.spines[["top", "right"]].set_visible(False)
    plt.tight_layout()
    plt.show()

def ver_trajeto(pontos, coordenadas, titulo="Trajeto simbólico (mapa fictício)"):
    """Desenha pontos fictícios ligados na ordem dos registros. Coordenadas inventadas, sem relação com mapas reais."""
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(6, 4))
    xs = [coordenadas[p[1]][0] for p in pontos]
    ys = [coordenadas[p[1]][1] for p in pontos]
    ax.plot(xs, ys, "--", color=_CINZA, zorder=1)
    for i in range(len(pontos) - 1):
        ax.annotate("", xy=(xs[i + 1], ys[i + 1]), xytext=(xs[i], ys[i]),
                    arrowprops=dict(arrowstyle="->", color=_AZUL2, lw=2))
    ax.scatter(xs, ys, s=160, color=_AMARELO, edgecolor=_AZUL, zorder=2)
    for (hora, local), x, y in zip(pontos, xs, ys):
        ax.text(x, y + 0.35, f"{local}\n{hora}", ha="center", fontsize=9, color=_AZUL)
    ax.set_xlim(min(xs) - 1.5, max(xs) + 1.5)
    ax.set_ylim(min(ys) - 1, max(ys) + 1.5)
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_title(titulo, loc="left", fontsize=11, color=_AZUL)
    plt.tight_layout()
    plt.show()

def ver_indicadores(indicadores, titulo="Indicadores"):
    """Cartões de indicadores: {rótulo: valor}."""
    corpo = "".join(f'<div class="cx" style="border-color:#0F2A4A;min-width:120px"><div class="nm">{_h.escape(str(k))}</div>'
                    f'<div class="vl" style="font-size:22px">{_h.escape(str(v))}</div></div>' for k, v in indicadores.items())
    _mostrar(corpo, "📊 " + titulo)

def ver_convergencia(fontes, destino, depois=(), titulo="Integração das informações"):
    """Várias fontes convergindo para um destino, seguido de etapas (substitui o Mermaid no Colab)."""
    cores = ["#2F5D8A", "#1F7A4C", "#7C3AED", "#0F766E", "#A16207", "#C2410C", "#15803D", "#B91C1C"]
    col1 = "".join(f'<div class="flx" style="background:{cores[i % len(cores)]};display:block;margin:4px 0">{_h.escape(f)} ➜</div>'
                   for i, f in enumerate(fontes))
    seq = '<span class="seta"> ➜ </span>'.join(f'<div class="flx" style="background:#0F2A4A">{_h.escape(e)}</div>' for e in [destino] + list(depois))
    _mostrar(f'<table style="border:none"><tr><td style="border:none;vertical-align:middle">{col1}</td>'
             f'<td style="border:none;vertical-align:middle">{seq}</td></tr></table>', titulo)

def conferir(resposta, esperado, explicacao=""):
    """Feedback de previsão. Compara sem diferenciar maiúsculas e espaços."""
    norm = lambda x: str(x).strip().lower().replace(",", ".")
    if str(resposta).strip() == "":
        _mostrar('<div class="no">✍️ Preencha a sua resposta no campo ao lado e execute de novo.</div>')
    elif norm(resposta) == norm(esperado):
        _mostrar(f'<div class="ok">✅ <b>Isso mesmo!</b> {_h.escape(explicacao)}</div>')
    else:
        _mostrar(f'<div class="no">🔎 <b>Ainda não.</b> Você respondeu <code>{_h.escape(str(resposta))}</code>. '
                 f'Execute a célula de código, observe a saída e tente de novo. {_h.escape(explicacao)}</div>')

def conferir_construcao(obtido, esperado, dica=""):
    """Feedback para as células de construção (modalidade Construir)."""
    if obtido is None:
        _mostrar('<div class="no">🛠️ Complete a célula acima (substitua o <code>None</code>) e execute as duas de novo.</div>')
    elif obtido == esperado:
        _mostrar('<div class="ok">✅ <b>Funcionou!</b> O resultado confere com o esperado.</div>')
    else:
        _mostrar(f'<div class="no">🔎 Obtido: <code>{_h.escape(repr(obtido))}</code>. Ainda não confere. {_h.escape(dica)}</div>')

print("✅ Infraestrutura didática pronta. Pode seguir para as próximas células.")
'''
