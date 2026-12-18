"""Copia la sección SEB del repo privado a docs/01curso/seb y prepara la descarga
de la carpeta de aula.

Uso:  python scripts/sync_seb.py <ruta a la carpeta seb del repo privado>

- seb/paginas/*  -> docs/01curso/seb/   (páginas protegidas con contraseña: level seb)
- seb/simulacro01/ -> simulacro01.tar.gz incrustado (donde ponga {{ DESCARGA_SIMULACRO01 }}) como enlace data:
- seb/simulacro02/ -> lo mismo para el simulacro 2 (simulacro02.tar.gz, {{ DESCARGA_SIMULACRO02 }})
  y, para wget, simulacro01.tar.gz.enc y simulacro02.tar.gz.enc cifrados con PASS_SEB
  Así el archivo queda DENTRO de la página cifrada y no se publica como fichero suelto.
  No se incluyen la solución ni carpetas o ficheros generados en el aula.
Lo usan la Action de despliegue y previsualizar.bat. docs/01curso/seb está en .gitignore.
"""
import base64
import io
import os
import shutil
import subprocess
import sys
import tarfile
import time
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs" / "01curso" / "seb"
EXCLUIR = {"solucion", "entregas", "registros", "recogidas", "docker-compose.yml",
           "nginx.conf", "credenciales.txt", "usuarios.csv", "simulacro.seb", "index.html"}
TEXTO = {".sh", ".bats", ".bash", ".md", ".csv", ".txt", ".html", "", ".yml", ".conf"}
AULAS = {"simulacro01": "{{ DESCARGA_SIMULACRO01 }}", "simulacro02": "{{ DESCARGA_SIMULACRO02 }}"}
EJECUTABLES = {".sh", ".bats"}


def empaquetar(aula: Path, nombre: str) -> bytes:
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w:gz") as tar:
        for f in sorted(aula.rglob("*")):
            rel = f.relative_to(aula)
            if any(p in EXCLUIR for p in rel.parts) or not f.is_file():
                continue
            datos = f.read_bytes()
            if f.suffix in TEXTO or f.name in {"Dockerfile", "passwd", ".dockerignore"}:
                datos = datos.replace(b"\r\n", b"\n")      # Linux: sin finales CRLF
            info = tarfile.TarInfo(f"{nombre}/{rel.as_posix()}")
            info.size = len(datos)
            info.mtime = int(time.time())
            info.mode = 0o755 if f.suffix in EJECUTABLES or f.name == "reiniciar-sistema" else 0o644
            tar.addfile(info, io.BytesIO(datos))
    return buf.getvalue()


def main() -> None:
    origen = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("../privado/seb")
    if not (origen / "paginas").is_dir():
        sys.exit(f"No encuentro {origen / 'paginas'}")
    if DOCS.exists():
        shutil.rmtree(DOCS)
    shutil.copytree(origen / "paginas", DOCS)

    clave = os.environ.get("PASS_SEB", "").strip()
    for nombre, marca in AULAS.items():
        if not (origen / nombre).is_dir():
            continue
        paquete = empaquetar(origen / nombre, nombre)
        b64 = base64.b64encode(paquete).decode()
        boton = (
            f'<a class="md-button md-button--primary" download="{nombre}.tar.gz" '
            f'href="data:application/gzip;base64,{b64}">⬇️ Descargar {nombre}.tar.gz</a> '
            f"<small>({len(paquete) / 1024:.0f} KB)</small>"
        )
        for pagina in DOCS.glob("*.md"):        # la marca puede estar en cualquier página
            texto = pagina.read_text(encoding="utf-8")
            if marca in texto:
                pagina.write_text(texto.replace(marca, boton), encoding="utf-8")
        # Copia CIFRADA para descargar con wget desde Ubuntu (misma clave que la página).
        # Descifrar: openssl enc -d -aes-256-cbc -pbkdf2 -iter 100000 -pass pass:CLAVE -in NOMBRE.tar.gz.enc | tar -xz
        if clave and shutil.which("openssl"):
            subprocess.run(
                ["openssl", "enc", "-aes-256-cbc", "-pbkdf2", "-iter", "100000", "-salt",
                 "-pass", "env:PASS_SEB", "-out", str(DOCS / f"{nombre}.tar.gz.enc")],
                input=paquete, check=True, env={**os.environ, "PASS_SEB": clave})
            print(f"SEB: {nombre}.tar.gz.enc cifrado para wget")
        print(f"SEB: {nombre}.tar.gz de {len(paquete)} bytes")
    print(f"SEB: {len(list(DOCS.glob('*.md')))} páginas")

if __name__ == "__main__":
    main()
