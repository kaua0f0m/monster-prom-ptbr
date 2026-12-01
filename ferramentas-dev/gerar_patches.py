"""Gera dados/*.patch e dados/manifesto.json comparando os originais (backup/*.orig) com os arquivos traduzidos do jogo.
Uso: python ferramentas-dev/gerar_patches.py <pasta_backup_com_orig> <MonsterProm_Data traduzido>"""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mppt import delta

orig, trad = sys.argv[1], sys.argv[2]
SO = set(sys.argv[3].split(",")) if len(sys.argv) > 3 else None   # opcional: só estes arquivos (para rodar em paralelo)
MAN = sys.argv[4] if len(sys.argv) > 4 else "manifesto.json"
saida = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "dados")
man = {}
for nome in sorted(os.listdir(orig)):
    if not nome.endswith(".orig"):
        continue
    arq = nome[:-5]
    if SO and arq not in SO:
        continue
    a = open(os.path.join(orig, nome), "rb").read()
    b = open(os.path.join(trad, arq), "rb").read()
    if a == b:
        continue
    extra = arq + ".resS" if arq.endswith(".assets") and arq != "resources.assets" and os.path.isfile(os.path.join(trad, arq + ".resS")) else None
    fonte = a + (open(os.path.join(trad, extra), "rb").read() if extra else b"")
    t0 = time.time()
    p = delta.gerar(fonte, b)
    assert delta.aplicar(fonte, p) == b
    open(os.path.join(saida, arq + ".patch"), "wb").write(p)
    man[arq] = {"patch": arq + ".patch", "original": delta.sha1(a), "traduzido": delta.sha1(b),
                "resS": extra, "resS_sha1": delta.sha1(fonte[len(a):]) if extra else None}
    print(f"{arq:24} {len(a):>11} -> {len(b):>11}  patch {len(p):>11}  ({time.time() - t0:.0f}s)", flush=True)
json.dump(man, open(os.path.join(saida, MAN), "w", encoding="utf-8"), indent=1)
print("total", sum(os.path.getsize(os.path.join(saida, m["patch"])) for m in man.values()))
