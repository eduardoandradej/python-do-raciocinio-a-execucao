# Executa cada notebook em um kernel limpo e confere:
#  - formato nbformat válido;
#  - nenhuma célula falha, exceto as marcadas "raises-exception" (erros de propósito), que DEVEM falhar;
#  - toda conferência de previsão/construção recebe feedback (sem "Execute primeiro").
# Uso (a partir da raiz): python3 colab/ferramentas/validar_notebooks.py [kernel]
import sys, os, glob, re, nbformat
from nbclient import NotebookClient
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gabaritos import G

kernel = sys.argv[1] if len(sys.argv) > 1 else "python3"
COM_RESPOSTAS = "--respostas" in sys.argv  # preenche previsões e construções com o gabarito

def preencher(nb, itens):
    """Escreve as respostas nos formulários e as soluções nas células de construção."""
    fila = list(itens)
    for i, c in enumerate(nb.cells):
        if c.cell_type == "markdown" and c.source.startswith("#### 🔮 Previsão"):
            alvo = "P"
        elif c.cell_type == "markdown" and c.source.startswith("#### 🛠️ Construir"):
            alvo = "C"
        else:
            continue
        item = fila.pop(0)
        assert item[0] == alvo, (i, item)
        if alvo == "P":
            j = next(k for k in range(i + 1, len(nb.cells)) if "🔮 Sua previsão" in nb.cells[k].source)
            nb.cells[j].source = nb.cells[j].source.replace('resposta = ""', "resposta = " + repr(item[1]), 1)
        else:
            nb.cells[i + 1].source = item[1]
    assert not fila, "itens de gabarito sobrando"

falhas = 0
for caminho in sorted(glob.glob("colab/**/*.ipynb", recursive=True)):
    nb = nbformat.read(caminho, as_version=4)
    nbformat.validate(nb)
    if COM_RESPOSTAS:
        preencher(nb, G.get(caminho, []))
    NotebookClient(nb, kernel_name=kernel, timeout=120, allow_errors=True).execute()
    problemas = []
    for i, c in enumerate(nb.cells):
        if c.cell_type != "code":
            continue
        erro = any(o.get("output_type") == "error" for o in c.outputs)
        esperado = "raises-exception" in c.metadata.get("tags", [])
        if erro != esperado:
            nome = [o.get("ename") for o in c.outputs if o.get("output_type") == "error"]
            problemas.append(f"célula {i}: erro={erro} esperado={esperado} {nome}")
        texto = "".join(o.get("text", "") + str(o.get("data", {}).get("text/html", "")) for o in c.outputs)
        if "Execute primeiro" in texto or "Execute as etapas" in texto:
            problemas.append(f"célula {i}: conferência sem dados")
        if COM_RESPOSTAS and ("Sua previsão" in c.source or "Verificar a construção" in c.source):
            if "Isso mesmo" not in texto and "Funcionou" not in texto:
                problemas.append(f"célula {i}: gabarito não aceito -> {re.sub('<[^>]+>', '', texto)[:160]}")
    n_code = sum(c.cell_type == "code" for c in nb.cells)
    print(("OK  " if not problemas else "FALHA ") + caminho, f"({n_code} células de código)")
    for p in problemas:
        print("     ", p)
    falhas += bool(problemas)
print("Notebooks com falha:", falhas)
sys.exit(1 if falhas else 0)
