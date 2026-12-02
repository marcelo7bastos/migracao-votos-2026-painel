"""Pede ao Codex a avaliação de uma etapa, pela rubrica fixa, a partir de um dossiê.

Uso:
  python -X utf8 scripts/avaliar_codex.py 08 1            # 1ª avaliação (nova sessão)
  python -X utf8 scripts/avaliar_codex.py 08 2 <sessão>   # 2ª avaliação (retoma a sessão da 1ª)

Lê `docs/avaliacoes/<etapa>_dossie_<n>.md` e grava a resposta em `docs/avaliacoes/<etapa>_avaliacao_<n>.md`.
O Codex roda em modo somente leitura; o id da sessão fica em `docs/avaliacoes/<etapa>_sessao.txt`.
"""
import glob
import json
import os
import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
PASTA = RAIZ / "docs" / "avaliacoes"
etapa, n = sys.argv[1], sys.argv[2]
codex = sorted(glob.glob(os.path.expandvars(r"%USERPROFILE%\.vscode\extensions\openai.chatgpt-*-win32-x64\bin\windows-x86_64\codex.exe")))[-1]
dossie = (PASTA / f"{etapa}_dossie_{n}.md").read_text("utf-8")
saida = PASTA / f"{etapa}_avaliacao_{n}.md"

instrucao = f"""Você é um professor avaliando a etapa {etapa} de um estudo de ciência de dados eleitoral (projeto em C:\\dados\\migracao-votos-2026).
Avalie SOMENTE pela rubrica fixa em docs/RUBRICA_AVALIACAO.md (leia-a). Esta é a avaliação nº {n} desta etapa.
Regras: modo somente leitura; não execute notebooks nem cálculos pesados; você pode abrir os arquivos citados no dossiê para conferir afirmações,
mas seja econômico (no máximo 4 arquivos). Responda em português, no formato da seção "Formato da resposta do avaliador" da rubrica,
com nota de cada critério (0 a 1), nota final com uma casa decimal, falha grave, até 3 correções prioritárias e o conselho técnico pedido.
Seja rigoroso e específico; não elogie sem motivo. No máximo 450 palavras.

DOSSIÊ:
{dossie}"""
if n == "1":
    cmd = [codex, "exec", "--sandbox", "read-only", "--skip-git-repo-check", "-C", str(RAIZ), "-o", str(saida), "-"]
else:
    sessao = sys.argv[3] if len(sys.argv) > 3 else (PASTA / f"{etapa}_sessao.txt").read_text().strip()
    instrucao = ("Segunda avaliação da mesma etapa, depois das correções. Compare com as suas críticas da 1ª avaliação "
                 "e avalie pela mesma rubrica, no mesmo formato.\n\n" + instrucao)
    cmd = [codex, "exec", "resume", sessao, "-c", 'sandbox_mode="read-only"', "--skip-git-repo-check", "-o", str(saida), "-"]
p = subprocess.run(cmd, input=instrucao, text=True, encoding="utf-8", capture_output=True, cwd=RAIZ)
log = p.stdout + p.stderr
m = re.search(r"session id: ([0-9a-f-]{36})", log)
if m and n == "1":
    (PASTA / f"{etapa}_sessao.txt").write_text(m.group(1))
tokens = re.findall(r"tokens used\s*\n?\s*([\d.,]+)", log)
print("código:", p.returncode, "| sessão:", m.group(1) if m else "?", "| tokens:", tokens[-1] if tokens else "?")
print(saida.read_text("utf-8") if saida.exists() else log[-3000:])
