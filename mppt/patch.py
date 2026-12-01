"""Aplica os patches da tradução nos arquivos do jogo, conferindo a versão de tudo antes."""
import json
import os

from . import delta
from .core import DATA, dados_dir


def aplicar(bk, log=print):
    man = json.load(open(os.path.join(dados_dir(), "manifesto.json"), encoding="utf-8"))
    bk_de = lambda r: os.path.join(bk.orig, *r.split("/"))
    # 1) confere tudo antes de mexer em qualquer arquivo
    for arq, m in man.items():
        r = DATA + "/" + arq
        h = delta.sha1(open(bk.atual(r), "rb").read())
        if h == m["original"]:
            pass
        elif os.path.isfile(bk_de(r)) and delta.sha1(open(bk_de(r), "rb").read()) == m["original"]:
            pass   # já instalada antes: parte do backup
        elif h == m["traduzido"]:
            raise SystemExit("A tradução já está instalada, mas não achei o backup do original. Verifique a integridade dos arquivos na Steam e rode de novo.")
        else:
            raise SystemExit(f"O arquivo {arq} é de outra versão do jogo. Esta tradução foi feita para a build 20786767 da Steam.")
        if m.get("resS") and delta.sha1(open(bk.atual(DATA + "/" + m["resS"]), "rb").read()) != m["resS_sha1"]:
            raise SystemExit(f"O arquivo {m['resS']} é de outra versão do jogo. Esta tradução foi feita para a build 20786767 da Steam.")
    # 2) aplica
    for i, (arq, m) in enumerate(man.items(), 1):
        r = DATA + "/" + arq
        fonte = open(bk.original(r), "rb").read()
        if m.get("resS"):
            fonte += open(bk.atual(DATA + "/" + m["resS"]), "rb").read()
        novo = delta.aplicar(fonte, open(os.path.join(dados_dir(), m["patch"]), "rb").read())
        if delta.sha1(novo) != m["traduzido"]:
            raise SystemExit(f"O patch de {arq} não bateu. Nada foi trocado neste arquivo.")
        with open(bk.atual(r), "wb") as f:
            f.write(novo)
        bk.registrar(r)
        log(f"  [{i}/{len(man)}] {arq}")
