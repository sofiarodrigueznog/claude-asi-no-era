"""
Genera docs/presentacion/guion-video.pdf a partir de guion-video.md.

Usa el mismo filtro que el informe (docs/informe/pdf/filtro.lua). Requiere pandoc 3 y
xelatex. Uso, desde la raíz del repositorio:

    python docs/presentacion/pdf/compilar.py
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

CARPETA_PDF = Path(__file__).resolve().parent
CARPETA_PRESENTACION = CARPETA_PDF.parent
FILTRO = CARPETA_PRESENTACION.parent / "informe" / "pdf" / "filtro.lua"


def compilar(fuente: Path, salida: Path) -> None:
    """
    Entradas: el Markdown del guion y la ruta del PDF que se va a generar.
    Resultado: ninguno; escribe el PDF con pandoc y xelatex. Termina con error si
    pandoc falla.
    """
    comando = [
        "pandoc",
        str(fuente),
        "--from=markdown",
        f"--metadata-file={CARPETA_PDF / 'metadatos.yaml'}",
        f"--lua-filter={FILTRO}",
        "--pdf-engine=xelatex",
        f"--output={salida}",
    ]
    resultado = subprocess.run(comando, capture_output=True, text=True)
    if resultado.stderr:
        print(resultado.stderr, file=sys.stderr)
    if resultado.returncode != 0:
        sys.exit(resultado.returncode)


if __name__ == "__main__":
    destino = CARPETA_PRESENTACION / "guion-video.pdf"
    compilar(CARPETA_PRESENTACION / "guion-video.md", destino)
    print(f"PDF generado: {destino}")
