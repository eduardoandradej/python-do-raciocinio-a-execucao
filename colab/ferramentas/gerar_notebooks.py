# Gera todos os notebooks do laboratório virtual (execute a partir da raiz do repositório):
#   python3 colab/ferramentas/gerar_notebooks.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab_a import NOTEBOOKS_A
from lab_b import NOTEBOOKS_B
from rio import NOTEBOOKS_RIO
from pratica import NOTEBOOKS_PRATICA, exportar_dados

alvos = {}
for nome, f in {**NOTEBOOKS_A, **NOTEBOOKS_B}.items():
    alvos[f"colab/{nome}.ipynb"] = f
for nome, f in NOTEBOOKS_RIO.items():
    alvos[f"colab/caso-rio-morto/{nome}.ipynb"] = f
for nome, f in NOTEBOOKS_PRATICA.items():
    alvos[f"colab/pratica-integrada/{nome}.ipynb"] = f

for caminho, f in alvos.items():
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    f().salvar(caminho)
    print("gerado:", caminho)
os.makedirs("colab/pratica-integrada/dados", exist_ok=True)
exportar_dados("colab/pratica-integrada/dados/dados_ficticios.json")
print("gerado: colab/pratica-integrada/dados/dados_ficticios.json")
