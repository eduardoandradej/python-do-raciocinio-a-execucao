# Gera os notebooks da trilha (execute a partir da raiz do repositório):
#   python3 colab/ferramentas/gerar_notebooks.py
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from trilha import NOTEBOOKS, DADOS_CASO

for nome, f in NOTEBOOKS.items():
    f().salvar(f"colab/{nome}.ipynb")
    print("gerado:", f"colab/{nome}.ipynb")

# os mesmos dados do capítulo 10, em JSON, para consulta
ns = {}
exec(DADOS_CASO, ns)
dados = {k: ns[k] for k in ["documentos", "materiais", "registros", "apreensoes", "flagrantes", "dados_digitais", "procedimentos", "laudos"]}
os.makedirs("colab/dados", exist_ok=True)
with open("colab/dados/caso_rio_morto.json", "w", encoding="utf-8") as f:
    json.dump(dados, f, ensure_ascii=False, indent=2)
    f.write("\n")
print("gerado: colab/dados/caso_rio_morto.json")
