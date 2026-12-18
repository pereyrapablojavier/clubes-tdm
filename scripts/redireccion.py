#!/usr/bin/env python3
"""Arma la página de mudanza que se deja en la dirección vieja (github.io): lleva a la gente al dominio nuevo pasando sus favoritos y su
avance de la trivia (el navegador guarda esos datos por dirección, y no viajan solos). También limpia el service worker viejo.

  python scripts/redireccion.py --dominio https://mi-dominio.com --slug spin-tdm --salida /ruta/al/repo-viejo
"""
import argparse, re, sys
from pathlib import Path

PLANTILLAS = Path(__file__).resolve().parent.parent / "redireccion"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dominio", required=True, help="https://… sin barra final")
    ap.add_argument("--slug", default="spin-tdm", help="club cuyos datos se transfieren")
    ap.add_argument("--salida", required=True)
    a = ap.parse_args()
    dom = a.dominio.rstrip("/")
    if not re.fullmatch(r"(https://[a-z0-9.-]+\.[a-z]{2,}|http://localhost:[0-9]+)", dom):
        sys.exit("--dominio tiene que ser algo como https://mi-dominio.com")
    if not re.fullmatch(r"[a-z0-9-]+", a.slug):
        sys.exit("--slug inválido")
    out = Path(a.salida); out.mkdir(parents=True, exist_ok=True)
    html = (PLANTILLAS / "index.html").read_text().replace("<!--DOMINIO-->", dom).replace("<!--SLUG-->", a.slug)
    for n in ("index.html", "404.html"):
        (out / n).write_text(html)
    (out / "sw.js").write_text((PLANTILLAS / "sw.js").read_text())
    (out / ".nojekyll").write_text("")
    print(f"página de mudanza escrita en {out} → {dom}")


if __name__ == "__main__":
    main()
