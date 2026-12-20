"""Compila el informe LaTeX del Laboratorio 11 y verifica advertencias de maquetación."""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
MIKTEX_FALLBACK = Path(
    r"C:\Users\madar\AppData\Local\Programs\MiKTeX\miktex\bin\x64\pdflatex.exe"
)


def localizar_pdflatex() -> str:
    ejecutable = shutil.which("pdflatex")
    if ejecutable:
        return ejecutable
    if MIKTEX_FALLBACK.is_file():
        return str(MIKTEX_FALLBACK)
    raise SystemExit(
        "No se encontró pdflatex en PATH ni en la ruta de MiKTeX esperada. "
        "Instale o configure MiKTeX/TeX Live."
    )


def compilar() -> None:
    ejecutable = localizar_pdflatex()
    carpeta = BASE / "latex"
    orden = [ejecutable, "-interaction=nonstopmode", "-halt-on-error", "main.tex"]
    log = ""
    for pasada in range(1, 4):
        proceso = subprocess.run(orden, cwd=carpeta, capture_output=True, timeout=120)
        consola = proceso.stdout.decode("utf-8", errors="replace")
        (carpeta / f"compilacion_{pasada}.txt").write_text(consola, encoding="utf-8")
        if proceso.returncode:
            raise SystemExit(f"Falló compilación {pasada}:\n{consola[-4500:]}")
        log = (carpeta / "main.log").read_text(encoding="utf-8", errors="replace")
        print(f"Compilación {pasada}: correcta.")
        if (
            pasada >= 2
            and "Rerun to get" not in log
            and "Rerun to get outlines" not in log
        ):
            break

    problemas = [
        linea
        for linea in log.splitlines()
        if "Overfull" in linea
        or "undefined" in linea
        or "duplicate ignored" in linea
        or "Negative labelwidth" in linea
    ]
    if problemas:
        raise SystemExit("Revisar antes de publicar:\n" + "\n".join(problemas))
    print(f"PDF publicado: {carpeta / 'main.pdf'}")


if __name__ == "__main__":
    compilar()
