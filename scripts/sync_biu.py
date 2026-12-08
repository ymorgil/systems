"""Copia biu/utXX (todo menos la carpeta soluciones) del repo privado a docs/12biu/utXX
y genera la página docs/12biu/repositorio.md (una sola tabla con todas las UT).

Uso:  python scripts/sync_biu.py <ruta a la carpeta biu del repo privado>
Lo usan la Action de despliegue y previsualizar.bat. Las soluciones nunca se copian.
docs/12biu/utXX y repositorio.md están en .gitignore: no se guardan en este repo.
"""
import shutil
import sys
from html import escape
from pathlib import Path
from urllib.parse import quote

# UT: (título, color de fondo claro de su fila)
UTS = {
    "ut01": ("Almacenamiento y Cloud", "#ede3f7"),   # malva
    "ut02": ("Ecosistema Hadoop", "#e1effb"),        # azul flojito
    "ut03": ("Integridad de los datos", "#fde9d7"),  # naranja
    "ut04": ("Monitorización", "#e2f3e4"),           # verde
    "ut05": ("Business Intelligence", "#fdf6d3"),    # amarillo
}
COLAB = "https://colab.research.google.com/github/ymorgil/systems/blob/gh-pages/12biu"
DOCS = Path(__file__).resolve().parent.parent / "docs" / "12biu"
# La página se sirve en 12biu/repositorio/, así que los archivos están en ../utXX/
BASE = ".."
CELDA = 'style="padding:.5em 1em"'


def a(href: str, texto: str, nueva: bool = False) -> str:
    extra = ' target="_blank" rel="noopener"' if nueva else ""
    return f'<a href="{href}"{extra}>{texto}</a>'


def filas_ut(ut: str, carpeta: Path) -> list[str]:
    filas = []
    for f in sorted(p for p in carpeta.rglob("*") if p.is_file()):
        rel = f.relative_to(carpeta).as_posix()
        url = f"{BASE}/{ut}/{quote(rel)}"
        if f.suffix == ".md":
            abrir = a(url[:-3] + "/", "Leer") + " 🔒"
        elif f.suffix == ".ipynb":
            abrir = (a(f"{COLAB}/{ut}/{quote(rel)}", "Abrir en Colab", True)
                     + " · " + a(url, "Descargar"))
        elif f.suffix.lower() in {".png", ".jpg", ".jpeg", ".svg", ".gif"}:
            continue  # imágenes de los enunciados
        else:
            abrir = a(url, "Descargar")
        filas.append(f"<tr><td {CELDA}><code>{escape(rel)}</code></td><td {CELDA}>{abrir}</td></tr>")
    return filas


def main() -> None:
    origen = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    tabla = ['<table class="biu-repo" style="width:100%;display:table">']
    for ut, (titulo, color) in UTS.items():
        destino = DOCS / ut
        if destino.exists():
            shutil.rmtree(destino)
        destino.mkdir(parents=True)
        carpeta = origen / ut if origen else None
        if carpeta and carpeta.is_dir():
            shutil.copytree(carpeta, destino, dirs_exist_ok=True,
                            ignore=shutil.ignore_patterns(".gitkeep", "soluciones"))
        filas = filas_ut(ut, destino)
        tabla.append(
            f'<tr><th colspan="2" style="background:{color};color:#000;font-weight:700;'
            f'font-size:1.05em;padding:.7em 1em;text-align:left">'
            f"{ut.upper()} · {escape(titulo)}</th></tr>")
        tabla.append(f'<tr><th {CELDA}>Archivo</th><th {CELDA}>Abrir</th></tr>')
        tabla += filas or [f'<tr><td colspan="2" {CELDA}><em>Todavía no hay materiales: '
                           "se añaden cuando empecemos la unidad.</em></td></tr>"]
        print(f"{ut}: {len(filas)} archivos")
    tabla.append("</table>")
    pagina = [
        "---", 'level: ""', "---", "",
        "# Repositorio de BIU", "",
        "Materiales del módulo por unidad de trabajo. Los cuadernos se abren directamente en "
        "Google Colab (recuerda **Archivo › Guardar una copia en Drive**). Los enunciados "
        "marcados con 🔒 piden la contraseña del módulo.", "",
        *tabla, "",
    ]
    (DOCS / "repositorio.md").write_text("\n".join(pagina), encoding="utf-8")


if __name__ == "__main__":
    main()
