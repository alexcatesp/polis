"""Verifica que cada cita literal de citas.json aparece tal cual en el PDF original.

Qué hace:
  1. Comprueba la huella SHA-256 de cada PDF (para saber que es el mismo documento).
  2. Extrae el texto de cada página del PDF y busca cada cita (o cada fragmento de una cita
     compuesta, que deben estar todos en la MISMA página).
  3. Con --escribir, rellena la página en citas.json y regenera citas.md.

Comparación: se ignoran espacios, saltos de línea, guiones y comillas (el PDF parte las líneas
y los guiones); se respetan letras, dígitos, comas y puntos. Es decir, "3.2" nunca coincide con "32".

Los PDFs NO están en el repositorio (licencias no compatibles con CC0 y peso). Cada persona
los descarga en docs/Agua/ con el nombre indicado en citas.json ("archivo").

Uso (desde la raíz del repo):
    python necesidades/agua/modelos/verificar_citas.py            # solo verifica
    python necesidades/agua/modelos/verificar_citas.py --escribir # además actualiza páginas y citas.md
Requiere PyMuPDF:  pip install pymupdf
"""
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

try:
    import pymupdf
except ImportError:  # versiones antiguas de PyMuPDF
    import fitz as pymupdf

RAIZ = Path(__file__).resolve().parents[3]
JSON = RAIZ / "necesidades" / "agua" / "citas.json"
MD = RAIZ / "necesidades" / "agua" / "citas.md"

# Caracteres que se ignoran al comparar: espacios, guiones/rayas, comillas, guion blando
IGNORAR = re.compile(r"[\s­\-‐-―−'\"‘’‚‛“”„«»]+")


def normalizar(texto: str) -> str:
    texto = unicodedata.normalize("NFKC", texto)
    return IGNORAR.sub("", texto)


def sha256(ruta: Path) -> str:
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


def cargar_paginas(ruta: Path):
    doc = pymupdf.open(ruta)
    paginas = []
    for i, pag in enumerate(doc):
        etiqueta = ""
        try:
            etiqueta = pag.get_label() or ""
        except Exception:
            pass
        paginas.append((i + 1, etiqueta, normalizar(pag.get_text())))
    return paginas


def fragmentos(cita: dict):
    c = cita["cita"]
    return c if isinstance(c, list) else [c]


def main() -> int:
    escribir = "--escribir" in sys.argv
    datos = json.loads(JSON.read_text(encoding="utf-8"))
    fuentes = datos["fuentes"]
    cache = {}
    errores = 0

    for clave, f in fuentes.items():
        ruta = RAIZ / f["archivo"]
        if not ruta.exists():
            print(f"[FALTA ] {clave}: no existe {f['archivo']}")
            f["_ok"] = False
            errores += 1
            continue
        huella = sha256(ruta)
        if not f.get("sha256"):
            f["sha256"] = huella
            print(f"[HUELLA] {clave}: registrada {huella[:16]}…")
        elif f["sha256"] != huella:
            print(f"[HUELLA] {clave}: DISTINTA a la registrada ({huella[:16]}… ≠ {f['sha256'][:16]}…). ¿Otra edición?")
            errores += 1
        f["_ok"] = True
        cache[clave] = cargar_paginas(ruta)

    for c in datos["citas"]:
        clave = c["fuente"]
        if clave not in cache:
            c["_estado"] = "sin PDF"
            continue
        encontradas = []
        for num, etiqueta, texto in cache[clave]:
            if all(normalizar(fr) in texto for fr in fragmentos(c)):
                encontradas.append((num, etiqueta))
        if not encontradas:
            print(f"[FALLA ] {c['id']}: la cita NO aparece en {fuentes[clave]['archivo']}")
            c["_estado"] = "NO ENCONTRADA"
            errores += 1
            continue
        previa = c.get("pagina_pdf")
        paginas = [n for n, _ in encontradas]
        if previa is not None and previa not in paginas:
            print(f"[PAGINA] {c['id']}: registrada p. {previa} pero aparece en p. {paginas}")
            errores += 1
        if escribir:
            n, etiqueta = encontradas[0]
            c["pagina_pdf"] = n
            c["pagina_impresa"] = etiqueta
            c["tambien_en_paginas"] = paginas[1:]
        c["_estado"] = "verificada"
        print(f"[OK    ] {c['id']}: p. PDF {paginas}")

    if escribir:
        limpio = json.loads(json.dumps(datos))
        for f in limpio["fuentes"].values():
            f.pop("_ok", None)
        for c in limpio["citas"]:
            c.pop("_estado", None)
        JSON.write_text(json.dumps(limpio, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
        MD.write_text(generar_md(limpio), encoding="utf-8", newline="\n")
        print(f"Escrito {JSON.name} y {MD.name}")

    print("RESULTADO:", "TODO VERIFICADO" if errores == 0 else f"{errores} PROBLEMA(S)")
    return 1 if errores else 0


def generar_md(datos: dict) -> str:
    fuentes = datos["fuentes"]
    out = [
        "# Citas literales verificadas (agua)",
        "",
        "> **Generado automáticamente** por [`modelos/verificar_citas.py`](modelos/verificar_citas.py) a partir de [`citas.json`](citas.json). No editar a mano.",
        ">",
        "> Cada cita es un texto copiado literalmente del documento original; el script comprueba que aparece **tal cual** en la página indicada del PDF (ignorando saltos de línea, guiones y comillas). Las páginas son las del PDF; entre paréntesis, la numeración impresa si el documento la tiene.",
        ">",
        "> Los PDFs no están en el repositorio. Para reproducir la comprobación, descárgalos en `docs/Agua/` con el nombre indicado en cada fuente y ejecuta el script.",
        "",
        "## Fuentes",
        "",
        "| Clave | Referencia | Archivo local | SHA-256 | Licencia |",
        "|---|---|---|---|---|",
    ]
    for k, f in fuentes.items():
        out.append(f"| `{k}` | {f['referencia']} | `{Path(f['archivo']).name}` | `{f['sha256'][:16]}…` | {f['licencia']} |")
    out += ["", "## Citas", ""]
    for c in datos["citas"]:
        f = fuentes[c["fuente"]]
        pag = f"p. PDF {c['pagina_pdf']}"
        if c.get("pagina_impresa"):
            pag += f" (impresa {c['pagina_impresa']})"
        out.append(f"### {c['id']}")
        out.append("")
        out.append(f"**Afirmación que respalda:** {c['afirmacion']}")
        out.append("")
        for fr in fragmentos(c):
            for linea in fr.splitlines() or [fr]:
                out.append(f"> {linea}")
            out.append(">")
        out.pop()  # quitar último separador
        out.append("")
        out.append(f"— {f['referencia']} **{pag}.** Fuente: `{c['fuente']}`.")
        if c.get("tambien_en_paginas"):
            out.append("")
            out.append("*También aparece en las páginas PDF: " + ", ".join(str(n) for n in c["tambien_en_paginas"]) + ".*")
        if len(fragmentos(c)) > 1:
            out.append("")
            out.append("*Cita compuesta: los fragmentos están en la misma página del original, en ese orden o separados por otro texto de la tabla o del párrafo.*")
        if c.get("nota"):
            out.append("")
            out.append(f"*Nota:* {c['nota']}")
        out.append("")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    sys.exit(main())
