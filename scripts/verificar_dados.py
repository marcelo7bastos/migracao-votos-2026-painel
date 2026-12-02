"""Confere os dados de origem contra o manifesto (tamanho e SHA-256).

Uso, na raiz do projeto:
    python scripts/verificar_dados.py                # confere dados.raw/
    python scripts/verificar_dados.py caminho/pasta  # outra cópia (ex.: baixada do Drive)

A pasta deve conter manifesto.json, como em dados.raw/ ou 01_origem_tse/ no Drive.
"""
import hashlib
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def sha256(caminho: Path) -> str:
    h = hashlib.sha256()
    with caminho.open("rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


def main() -> int:
    pasta = Path(sys.argv[1]) if len(sys.argv) > 1 else RAIZ / "dados.raw"
    manifesto = json.loads((pasta / "manifesto.json").read_text("utf-8"))
    falhas = 0
    for nome, item in manifesto.items():
        arquivo = pasta / item["arquivo"].replace("\\", "/")
        if not arquivo.exists():
            print(f"FALTA   {nome}: {arquivo}")
            falhas += 1
            continue
        if arquivo.stat().st_size != item["bytes"]:
            print(f"TAMANHO {nome}: {arquivo.stat().st_size} != {item['bytes']}")
            falhas += 1
            continue
        if item.get("sha256") and sha256(arquivo) != item["sha256"]:
            print(f"SHA256  {nome}: hash diferente do manifesto")
            falhas += 1
            continue
        print(f"ok      {nome}")
    print(f"\n{len(manifesto) - falhas}/{len(manifesto)} arquivos conferem.")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
