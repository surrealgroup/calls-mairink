#!/usr/bin/env python3
"""Gera as paginas de cartao (confirmada, lembrete, ...) a partir de cartoes.json + cartao.template.html.
Uso: python3 _fonte/gerar.py   (rode na raiz do repo; confere a norma antes de gravar)."""
import json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
cfg = json.load(open(os.path.join(AQUI, "cartoes.json"), encoding="utf-8"))
tpl = open(os.path.join(AQUI, "cartao.template.html"), encoding="utf-8").read()
erros = []
for c in cfg["cartoes"]:
    if len(c["resumo"]) > 125: erros.append(f'{c["slug"]}: resumo com {len(c["resumo"])} caracteres (maximo 125)')
    if len(c["titulo"]) > 60: erros.append(f'{c["slug"]}: titulo com {len(c["titulo"])} caracteres (maximo 60)')
    if any(x in c["titulo"] + c["resumo"] for x in ("\u2014", "\u2013")): erros.append(f'{c["slug"]}: travessao proibido')
    if c["destino"] not in cfg["destinos"]: erros.append(f'{c["slug"]}: destino desconhecido')
if erros:
    print("\n".join(erros)); sys.exit(1)
for c in cfg["cartoes"]:
    d = cfg["destinos"][c["destino"]]
    h = (tpl.replace("@T@", c["titulo"]).replace("@R@", c["resumo"]).replace("@S@", c["slug"])
            .replace("@I@", cfg["imagem"]).replace("@W@", str(cfg["imagem_largura"])).replace("@H@", str(cfg["imagem_altura"])).replace("@C@", cfg["twitter_card"]).replace("@P@", d["param"]).replace("@D@", d["base"]))
    os.makedirs(os.path.join(RAIZ, c["slug"]), exist_ok=True)
    open(os.path.join(RAIZ, c["slug"], "index.html"), "w", encoding="utf-8").write(h)
    print("ok", c["slug"])
