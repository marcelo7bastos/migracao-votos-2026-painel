"""Executa um notebook do projeto e salva as saídas nele, mesmo se houver erro.

Uso (na pasta do projeto, com o ambiente .venv):
    .venv\\Scripts\\python -X utf8 scripts\\executar_notebook.py 07_minimos_movimento.ipynb

Variáveis de ambiente de cada notebook (por exemplo, UFS ou PROCESSOS) podem ser definidas antes.
"""
import sys
import time
from pathlib import Path

import nbformat
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError

RAIZ = Path(__file__).resolve().parents[1]
nome = sys.argv[1]
nb = nbformat.read(RAIZ / nome, as_version=4)
cliente = NotebookClient(nb, timeout=None, kernel_name="python3", resources={"metadata": {"path": str(RAIZ)}})
inicio, codigo = time.time(), 0
try:
    cliente.execute()
except CellExecutionError:
    codigo = 1
finally:
    nbformat.write(nb, RAIZ / nome)
for celula in nb.cells:
    for saida in celula.get("outputs", []):
        if saida.output_type == "stream":
            print(saida.text, end="")
        elif saida.output_type == "error":
            print("EXCEÇÃO:", saida.ename, saida.evalue[:600])
print(f"\nTempo total do notebook: {(time.time() - inicio) / 60:.1f} min | código {codigo}")
sys.exit(codigo)
