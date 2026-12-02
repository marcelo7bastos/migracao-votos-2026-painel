"""Baixa do CDN oficial do TSE os 5 arquivos do piloto (Acre) e os JSONs de conferência.

Cada arquivo fica em pasta própria; manifesto.json registra origem, data, tamanho e SHA-256.
Um arquivo já baixado só é reaproveitado se o hash ainda bater com o manifesto.
"""
import hashlib, json, sys, urllib.request, zipfile
from datetime import datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
BRUTO = RAIZ / "dados" / "bruto"
MANIFESTO = BRUTO / "manifesto.json"
CDN = "https://cdn.tse.jus.br/estatistica/sead/odsele/"
API = "https://resultados.tse.jus.br/oficial/ele2026/"
FONTES = {
    "votos": CDN + "votacao_secao/votacao_secao_2026_BR.zip",
    "detalhe": CDN + "detalhe_votacao_secao/detalhe_votacao_secao_2026.zip",
    "locais": CDN + "eleitorado_locais_votacao/eleitorado_local_votacao_2026.zip",
    "perfil": CDN + "perfil_eleitor_secao/perfil_eleitor_secao_2026_AC.zip",
    "tte": CDN + "perfil_eleitor_tte/transf_temporaria_secao_2026.zip",
    "api_1t": API + "6257/dados/ac/ac-c0001-e006257-u.json",
    "api_2t": API + "6258/dados/ac/ac-c0001-e006258-u.json",
}

def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while b := f.read(1 << 20):
            h.update(b)
    return h.hexdigest()

def main():
    man = json.loads(MANIFESTO.read_text("utf-8")) if MANIFESTO.exists() else {}
    for nome, url in FONTES.items():
        destino = BRUTO / nome / url.rsplit("/", 1)[1]
        if nome in man and destino.exists() and sha256(destino) == man[nome]["sha256"]:
            print("já existe:", nome); continue
        destino.parent.mkdir(parents=True, exist_ok=True)
        parcial = destino.with_name(destino.name + ".parcial")
        with urllib.request.urlopen(url, timeout=120) as r, open(parcial, "wb") as f:
            esperado, modificado = r.headers.get("Content-Length"), r.headers.get("Last-Modified")
            while b := r.read(1 << 20):
                f.write(b)
        tam = parcial.stat().st_size
        if esperado and int(esperado) != tam and not url.endswith(".json"):
            sys.exit(f"{nome}: tamanho {tam}, esperado {esperado}")
        if url.endswith(".zip"):
            with zipfile.ZipFile(parcial) as z:
                if ruim := z.testzip():
                    sys.exit(f"{nome}: CRC inválido em {ruim}")
        parcial.replace(destino)
        man[nome] = {"url": url, "arquivo": str(destino.relative_to(RAIZ)), "bytes": tam,
                     "last_modified": modificado, "sha256": sha256(destino),
                     "baixado_em_utc": datetime.now(timezone.utc).isoformat(timespec="seconds")}
        MANIFESTO.write_text(json.dumps(man, ensure_ascii=False, indent=2), "utf-8")
        print(f"ok: {nome} {tam/1e6:.1f} MB | {modificado}", flush=True)

if __name__ == "__main__":
    main()
