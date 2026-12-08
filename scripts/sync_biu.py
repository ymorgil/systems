"""Copia biu/utXX (todo menos la carpeta soluciones) del repo privado a docs/12biu/utXX y genera la página docs/12biu/repositorio.md.

Uso:  python scripts/sync_biu.py <ruta a la carpeta biu del repo privado>
Lo usan la Action de despliegue y previsualizar.bat. Las soluciones nunca se copian.
docs/12biu/utXX está en .gitignore: no se guarda en este repo.
"""
import shutil
import sys
from pathlib import Path
from urllib.parse import quote

UTS = {
    "ut01": "Almacenamiento y Cloud",
    "ut02": "Ecosistema Hadoop",
    "ut03": "Integridad de los datos",
    "ut04": "Monitorización",
    "ut05": "Business Intelligence",
}
COLAB = "https://colab.research.google.com/github/ymorgil/systems/blob/gh-pages/12biu"
DOCS = Path(__file__).resolve().parent.parent / "docs" / "12biu"


def listado(ut: str, carpeta: Path) -> list[str]:
    """Filas de la tabla de una UT. Enlaces relativos a docs/12biu (donde está repositorio.md)."""
    filas = []
    for f in sorted(p for p in carpeta.rglob("*") if p.is_file()):
        rel = f.relative_to(carpeta).as_posix()
        enlace = f"{ut}/{quote(rel)}"
        if f.suffix == ".md":
            abrir = f"[Leer]({enlace}) 🔒"
        elif f.suffix == ".ipynb":
            abrir = f"[Abrir en Colab]({COLAB}/{enlace}){{:target=\"_blank\"}} · [Descargar]({enlace})"
        elif f.suffix.lower() in {".png", ".jpg", ".jpeg", ".svg", ".gif"}:
            continue  # imágenes de los enunciados
        else:
            abrir = f"[Descargar]({enlace})"
        filas.append(f"| `{rel}` | {abrir} |")
    return filas


def main() -> None:
    origen = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    pagina = [
        "---", 'level: ""', "---", "",
        "# Repositorio", "",
        "Materiales del módulo por unidad de trabajo. Los cuadernos se abren directamente en "
        "Google Colab (recuerda **Archivo › Guardar una copia en Drive**). Los enunciados "
        "marcados con 🔒 piden la contraseña del módulo.", "",
    ]
    for ut, titulo in UTS.items():
        destino = DOCS / ut
        if destino.exists():
            shutil.rmtree(destino)
        destino.mkdir(parents=True)
        carpeta = origen / ut if origen else None
        if carpeta and carpeta.is_dir():
            shutil.copytree(carpeta, destino, dirs_exist_ok=True,
                            ignore=shutil.ignore_patterns(".gitkeep", "soluciones"))
        filas = listado(ut, destino)
        pagina += [f"## {ut.upper()} · {titulo}", ""]
        pagina += (["| Archivo | Abrir |", "|---|---|", *filas] if filas
                   else ["!!! info \"Todavía no hay materiales\"",
                         "    Esta unidad se rellena cuando empecemos con ella."])
        pagina.append("")
        print(f"{ut}: {len(filas)} archivos")
    (DOCS / "repositorio.md").write_text("\n".join(pagina), encoding="utf-8")


if __name__ == "__main__":
    main()
