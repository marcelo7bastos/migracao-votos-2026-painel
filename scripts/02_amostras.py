"""Mostra cabeçalho e 5 primeiras linhas de cada base e grava saidas/amostras_5_linhas.xlsx.

Lê direto dos ZIPs, na ordem original do arquivo, e mantém todos os valores como texto.
"""
import csv, io, json, sys, time, zipfile
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font
from openpyxl.utils import get_column_letter

RAIZ = Path(__file__).resolve().parents[1]
MANIFESTO = RAIZ / "dados" / "bruto" / "manifesto.json"
# Base -> final do nome do CSV a abrir (há ZIPs com vários CSVs).
BASES = {"votos": "_BR.csv", "detalhe": "_BR.csv", "locais": "_AC.csv", "perfil": "_AC.csv", "tte": ".csv"}

limite = time.time() + 540
while True:
    man = json.loads(MANIFESTO.read_text("utf-8"))
    faltam = [b for b in BASES if b not in man]
    if not faltam: break
    if time.time() > limite: sys.exit(f"Ainda baixando: {faltam}")
    time.sleep(3)

wb = Workbook(); wb.remove(wb.active)
for base, fim in BASES.items():
    with zipfile.ZipFile(RAIZ / man[base]["arquivo"].replace("\\", "/")) as z:
        nomes = [n for n in z.namelist() if n.lower().endswith(".csv")]
        nome = next(n for n in nomes if n.endswith(fim))
        with z.open(nome) as f:
            leitor = csv.reader(io.TextIOWrapper(f, encoding="latin-1", newline=""), delimiter=";")
            cab = next(leitor); linhas = [next(leitor) for _ in range(5)]
    assert all(len(l) == len(cab) for l in linhas), base
    print(f"\n### {base} | {nome} | {len(cab)} colunas | {len(nomes)} CSV(s) no ZIP")
    print("| Coluna | 1 | 2 | 3 | 4 | 5 |\n|---|---|---|---|---|---|")
    for i, c in enumerate(cab):
        print(f"| `{c}` | " + " | ".join(l[i].replace("|", "\|") for l in linhas) + " |")
    ws = wb.create_sheet(base)
    ws.append(cab)
    for l in linhas: ws.append(l)
    for i, c in enumerate(cab, 1):
        ws.cell(1, i).font = Font(bold=True)
        ws.column_dimensions[get_column_letter(i)].width = min(45, max(len(c), *(len(l[i-1]) for l in linhas)) + 2)
        for r in range(2, 7): ws.cell(r, i).number_format = "@"
    ws.freeze_panes = "A2"
wb.save(RAIZ / "saidas" / "amostras_5_linhas.xlsx")
