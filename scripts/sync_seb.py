"""Copia la sección SEB del repo privado a docs/01curso/seb y prepara la descarga
de la carpeta de aula.

Uso:  python scripts/sync_seb.py <ruta a la carpeta seb del repo privado>

- seb/paginas/*  -> docs/01curso/seb/   (páginas protegidas con contraseña: level seb)
- seb/aula/      -> aula.tar.gz incrustado (donde ponga {{ DESCARGA_AULA }}) como enlace data:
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
MARCA = "{{ DESCARGA_AULA }}"


def empaquetar(aula: Path) -> bytes:
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w:gz") as tar:
        for f in sorted(aula.rglob("*")):
            rel = f.relative_to(aula)
            if any(p in EXCLUIR for p in rel.parts) or not f.is_file():
                continue
            datos = f.read_bytes()
            if f.suffix in TEXTO or f.name in {"Dockerfile", "passwd", ".dockerignore"}:
                datos = datos.replace(b"\r\n", b"\n")      # Linux: sin finales CRLF
            info = tarfile.TarInfo(f"aula/{rel.as_posix()}")
            info.size = len(datos)
            info.mtime = int(time.time())
            info.mode = 0o755 if f.suffix in {".sh", ".bats"} else 0o644
            tar.addfile(info, io.BytesIO(datos))
    return buf.getvalue()


def main() -> None:
    origen = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("../privado/seb")
    if not (origen / "paginas").is_dir():
        sys.exit(f"No encuentro {origen / 'paginas'}")
    if DOCS.exists():
        shutil.rmtree(DOCS)
    shutil.copytree(origen / "paginas", DOCS)

    paquete = empaquetar(origen / "aula")
    b64 = base64.b64encode(paquete).decode()
    boton = (
        f'<a class="md-button md-button--primary" download="aula.tar.gz" '
        f'href="data:application/gzip;base64,{b64}">⬇️ Descargar aula.tar.gz</a> '
        f"<small>({len(paquete) / 1024:.0f} KB)</small>"
    )
    for pagina in DOCS.glob("*.md"):        # la marca puede estar en cualquier página
        texto = pagina.read_text(encoding="utf-8")
        if MARCA in texto:
            pagina.write_text(texto.replace(MARCA, boton), encoding="utf-8")
    # Copia CIFRADA para descargar con wget desde Ubuntu (misma clave que la página).
    # Descifrar: openssl enc -d -aes-256-cbc -pbkdf2 -iter 100000 -pass pass:CLAVE -in aula.tar.gz.enc | tar -xz
    clave = os.environ.get("PASS_SEB", "").strip()
    if clave and shutil.which("openssl"):
        subprocess.run(
            ["openssl", "enc", "-aes-256-cbc", "-pbkdf2", "-iter", "100000", "-salt",
             "-pass", "env:PASS_SEB", "-out", str(DOCS / "aula.tar.gz.enc")],
            input=paquete, check=True, env={**os.environ, "PASS_SEB": clave})
        print("SEB: aula.tar.gz.enc cifrado para wget")
    print(f"SEB: {len(list(DOCS.glob('*.md')))} páginas, aula.tar.gz de {len(paquete)} bytes")


if __name__ == "__main__":
    main()
