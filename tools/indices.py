#!/usr/bin/env python3
"""Pone en los capítulos largos una línea «En este capítulo» con enlaces a sus apartados (##).

Uso: python3 tools/indices.py <carpeta>...      escribe o actualiza el bloque <!-- indice --> … <!-- /indice -->
     python3 tools/indices.py --comprobar        sale con 1 si algún bloque falta o está desfasado

Lo llama pdf/generar-guia.sh. El bloque va justo después de la línea de nivel (> 🟢/🔵/🔴/✅/📋) y entra en los
capítulos de al menos LINEAS líneas con al menos APARTADOS apartados. Generado: no lo edites a mano.
"""
import glob
import os
import re
import sys

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
SECCIONES = ("conceptos", "manejo-a6700", "retoques", "manejo-pixel-10-pro", "time-lapse")
LINEAS, APARTADOS = 200, 5
BLOQUE = re.compile(r"<!-- indice -->\n.*?\n<!-- /indice -->\n\n", re.S)


def slug(h):
    """El mismo algoritmo que tools/comprobar.py (y que GitHub)."""
    h = re.sub(r"<[^>]+>", "", h)
    h = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", h)
    h = h.strip().lower()
    h = re.sub(r"[^\w\- ]", "", h, flags=re.UNICODE)
    return h.replace(" ", "-")


def apartados(texto):
    vistos, codigo, out = {}, False, []
    for linea in texto.split("\n"):
        if linea.lstrip().startswith("```"):
            codigo = not codigo
        elif not codigo and re.match(r"^#{1,6} ", linea):
            titulo = re.sub(r"^#+ ", "", linea)
            b = slug(titulo)
            n = vistos.get(b, 0)
            vistos[b] = n + 1
            if linea.startswith("## "):
                out.append((titulo, b if n == 0 else f"{b}-{n}"))
    return out


def etiqueta(titulo):
    t = re.sub(r"\*\*?|`|_", "", titulo)
    t = re.sub(r"\s*\([^)]*\)", "", t)          # sin el paréntesis final: «Ejercicio (una tarde)» → «Ejercicio»
    t = re.sub(r"^\d+(\.\d+)*\.?\s*(·\s*)?", "", t)  # sin el número del apartado
    return t.strip().rstrip(":") or titulo


def con_indice(texto):
    """El texto con su bloque puesto al día (o sin bloque, si el capítulo no lo necesita)."""
    limpio = BLOQUE.sub("", texto)
    aps = apartados(limpio)
    if limpio.count("\n") < LINEAS or len(aps) < APARTADOS:
        return limpio
    m = re.search(r"^> (🟢|🔵|🔴|✅|📋).*\n\n", limpio, re.M)
    if not m:
        return limpio
    enlaces = " · ".join(f"[{etiqueta(t)}](#{s})" for t, s in aps)
    bloque = f"<!-- indice -->\n**En este capítulo:** {enlaces}\n<!-- /indice -->\n\n"
    return limpio[:m.end()] + bloque + limpio[m.end():]


def capitulos(carpetas):
    for d in carpetas:
        for f in sorted(glob.glob(f"{d}/[0-9][0-9]-*.md")):
            if not f.endswith("00-introduccion.md"):
                yield f


if __name__ == "__main__":
    if sys.argv[1:] == ["--comprobar"]:
        mal = [f for f in capitulos(SECCIONES) if con_indice(open(f, encoding="utf-8").read()) != open(f, encoding="utf-8").read()]
        for f in mal:
            print(f"{f}: el índice «En este capítulo» falta o está desfasado (ejecuta ./pdf/generar.sh)")
        sys.exit(1 if mal else 0)
    for f in capitulos(sys.argv[1:] or SECCIONES):
        viejo = open(f, encoding="utf-8").read()
        nuevo = con_indice(viejo)
        if nuevo != viejo:
            open(f, "w", encoding="utf-8").write(nuevo)
