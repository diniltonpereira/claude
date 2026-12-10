"""Baixa a mídia de posts que estão esperando arquivos hospedados fora do repositório.

Uso (roda no GitHub Actions, que alcança os sites externos):
    python ferramentas/baixar_midia.py

Em cada pasta posts/<slug>/ que tiver um baixar.yml no formato

    video.mp4: https://exemplo.com/arquivo.mp4

o script baixa cada arquivo para a pasta do post, apaga o baixar.yml e, se o
post.yml estiver com "status: aguardando_video", muda para "status: agendado".
Imprime os slugs alterados, um por linha.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import requests
import yaml

POSTS = Path(__file__).resolve().parent.parent / "posts"


def processar(pasta: Path) -> bool:
    pedido = pasta / "baixar.yml"
    itens = yaml.safe_load(pedido.read_text(encoding="utf-8")) or {}
    for nome, url in itens.items():
        destino = pasta / str(nome)
        if destino.exists() and destino.stat().st_size > 0:
            continue
        r = requests.get(str(url), timeout=300)
        r.raise_for_status()
        if not r.content:
            raise RuntimeError(f"{pasta.name}/{nome}: download vazio")
        destino.write_bytes(r.content)
        print(f"baixado {pasta.name}/{nome} ({len(r.content)} bytes)", file=sys.stderr)
    pedido.unlink()
    yml = pasta / "post.yml"
    texto = yml.read_text(encoding="utf-8")
    novo = re.sub(r"(?m)^status:\s*['\"]?aguardando_video['\"]?\s*$", "status: agendado", texto)
    if novo != texto:
        yml.write_text(novo, encoding="utf-8")
    return True


def main() -> int:
    falhas = 0
    for pedido in sorted(POSTS.glob("*/baixar.yml")):
        try:
            processar(pedido.parent)
            print(pedido.parent.name)
        except Exception as e:  # segue com os outros posts
            falhas += 1
            print(f"ERRO em {pedido.parent.name}: {e}", file=sys.stderr)
    return 1 if falhas else 0


if __name__ == "__main__":
    raise SystemExit(main())
