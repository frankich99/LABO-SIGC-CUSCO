"""Auditoria integral automatizada de los entregables del Laboratorio 12 (SIGC-CUSCO).

Verifica:
1. Consistencia matematica e invariantes de scripts/datos_lab12.py.
2. Imagenes requeridas en img/ (escudo.png y fig1..fig7.png).
3. Empaquetado de codigo en codigo/inventario_pares.json, codigo/antes (21 archivos,
   4858 LOC) y codigo/despues (24 archivos, 4026 LOC).
4. Configuraciones de analisis estatico en herramientas/ (eslint.config.mjs y
   sonar-project.properties) y bitacoras en evidencias/ (*.txt, *.json).
5. Informe PDF compilado (latex/main.pdf): 12..20 paginas, 0 ocurrencias de '??',
   frases clave y codigos de integrantes (133962, 103179, 210921), y >= 8 imagenes
   embebidas.
6. Renderizado opcional (--render) de todas las paginas de latex/main.pdf a PNG
   en scripts/_preview_pdf/page_XX.png a 150 DPI para inspeccion visual directa.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

try:
    import pymupdf as fitz
except ImportError:  # pragma: no cover
    import fitz

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import datos_lab12  # noqa: E402


PDF_PATH = ROOT / "latex" / "main.pdf"
IMG_DIR = ROOT / "img"
CODIGO_DIR = ROOT / "codigo"
INVENTARIO_JSON = CODIGO_DIR / "inventario_pares.json"
HERRAMIENTAS_DIR = ROOT / "herramientas"
EVIDENCIAS_DIR = ROOT / "evidencias"

EXPECTED_IMAGES = [
    "escudo.png",
    "fig1_eslint_antes.png",
    "fig2_sonarqube_antes_despues.png",
    "fig3_eslint_estandar_despues.png",
    "fig4_phpstan_pint_despues.png",
    "fig5_pest_validacion.png",
    "fig6_vitest_validacion.png",
    "fig7_comparativa_metricas.png",
]

EXPECTED_HERRAMIENTAS = [
    "eslint.config.mjs",
    "sonar-project.properties",
]

EXPECTED_EVIDENCIAS = [
    "eslint_antes.txt",
    "eslint_despues.txt",
    "eslint_validacion.txt",
    "metricas_antes_despues.json",
    "pest_validacion.txt",
    "phpstan_pint_validacion.txt",
    "vitest_validacion.txt",
    "vp_check_validacion.txt",
]


def verificar_codigo() -> dict:
    assert INVENTARIO_JSON.exists(), f"No existe {INVENTARIO_JSON}"
    inventario = json.loads(INVENTARIO_JSON.read_text(encoding="utf-8"))

    pares = inventario.get("pares", [])
    assert len(pares) == 8, f"Se esperaban 8 pares en inventario_pares.json, encontrados {len(pares)}"

    antes_dir = CODIGO_DIR / "antes"
    despues_dir = CODIGO_DIR / "despues"
    assert antes_dir.is_dir(), f"No existe directorio {antes_dir}"
    assert despues_dir.is_dir(), f"No existe directorio {despues_dir}"

    archivos_antes = sorted(p for p in antes_dir.rglob("*") if p.is_file())
    archivos_despues = sorted(p for p in despues_dir.rglob("*") if p.is_file())
    assert len(archivos_antes) == 21, (
        f"Se esperaban 21 archivos en codigo/antes, encontrados {len(archivos_antes)}"
    )
    assert len(archivos_despues) == 24, (
        f"Se esperaban 24 archivos en codigo/despues, encontrados {len(archivos_despues)}"
    )

    loc_antes = sum(len(p.read_text(encoding="utf-8").splitlines()) for p in archivos_antes)
    loc_despues = sum(len(p.read_text(encoding="utf-8").splitlines()) for p in archivos_despues)
    assert loc_antes == 4858, f"LOC en codigo/antes inesperadas: {loc_antes} (esperadas 4858)"
    assert loc_despues == 4026, f"LOC en codigo/despues inesperadas: {loc_despues} (esperadas 4026)"

    for par in pares:
        for item in par["antes"]["archivos"]:
            ruta = ROOT / item["ruta_extraida"]
            assert ruta.is_file(), f"Archivo extraido ANTES faltante: {ruta}"
        for item in par["despues"]["archivos"]:
            ruta = ROOT / item["ruta_extraida"]
            assert ruta.is_file(), f"Archivo extraido DESPUES faltante: {ruta}"

    return {
        "pares_inventariados": len(pares),
        "archivos_antes": len(archivos_antes),
        "archivos_despues": len(archivos_despues),
        "loc_antes": loc_antes,
        "loc_despues": loc_despues,
        "delta_loc": loc_despues - loc_antes,
    }


def verificar_herramientas_y_evidencias() -> dict:
    for nombre in EXPECTED_HERRAMIENTAS:
        ruta = HERRAMIENTAS_DIR / nombre
        assert ruta.is_file() and ruta.stat().st_size > 200, (
            f"Configuracion faltante o vacia en herramientas/: {ruta}"
        )

    for nombre in EXPECTED_EVIDENCIAS:
        ruta = EVIDENCIAS_DIR / nombre
        assert ruta.is_file() and ruta.stat().st_size > 100, (
            f"Evidencia faltante o vacia en evidencias/: {ruta}"
        )

    metricas = json.loads((EVIDENCIAS_DIR / "metricas_antes_despues.json").read_text(encoding="utf-8"))
    assert metricas, "metricas_antes_despues.json esta vacio"

    eslint_despues = (EVIDENCIAS_DIR / "eslint_despues.txt").read_text(encoding="utf-8")
    assert "0 problems (0 errors, 0 warnings)" in eslint_despues, (
        "eslint_despues.txt no registra '0 problems (0 errors, 0 warnings)'"
    )

    phpstan_pint = (EVIDENCIAS_DIR / "phpstan_pint_validacion.txt").read_text(encoding="utf-8")
    assert '"result":"passed"' in phpstan_pint and "[OK] No errors" in phpstan_pint, (
        "phpstan_pint_validacion.txt no confirma Pint passed y PHPStan [OK] No errors"
    )

    vp_check = (EVIDENCIAS_DIR / "vp_check_validacion.txt").read_text(encoding="utf-8")
    assert "All 126 files are correctly formatted" in vp_check, (
        "vp_check_validacion.txt no confirma formateo de los 126 archivos"
    )

    return {
        "herramientas_verificadas": len(EXPECTED_HERRAMIENTAS),
        "evidencias_verificadas": len(EXPECTED_EVIDENCIAS),
    }


def verificar_pdf(render_dir: Path | None = None) -> dict:
    assert PDF_PATH.is_file(), f"No existe {PDF_PATH}"
    doc = fitz.open(PDF_PATH)
    num_pages = len(doc)
    assert 12 <= num_pages <= 20, f"PDF fuera de rango (se esperaban 12..20 paginas): {num_pages}"

    if render_dir is not None:
        render_dir.mkdir(parents=True, exist_ok=True)
        for viejo in render_dir.glob("page_*.png"):
            viejo.unlink()

    import re

    full_text: list[str] = []
    total_images = 0
    for idx, page in enumerate(doc, start=1):
        txt = page.get_text("text")
        full_text.append(txt)
        total_images += len(page.get_images(full=True))
        if render_dir is not None:
            pix = page.get_pixmap(dpi=150)
            pix.save(render_dir / f"page_{idx:02d}.png")

    joined = "\n".join(full_text)
    patron_ref_rota = re.compile(
        r"(?:secci[oó]n|tabla|figura|listado|ecuaci[oó]n|p[aá]gina)\s+\?\?|\[\s*\?\?\s*\]",
        re.IGNORECASE,
    )
    referencias_rotas = patron_ref_rota.findall(joined)
    assert not referencias_rotas, (
        f"Se detectaron referencias LaTeX indefinidas ('??') en prosa: {referencias_rotas}"
    )
    log_path = ROOT / "latex" / "main.log"
    assert log_path.is_file(), f"No existe {log_path} para verificar warnings de compilacion"
    log_txt = log_path.read_text(encoding="utf-8", errors="ignore")
    for patron in ("Overfull", "undefined", "duplicate ignored", "Negative labelwidth"):
        assert patron not in log_txt, f"Advertencia '{patron}' detectada en main.log"
    ocurrencias_qq = len(referencias_rotas)

    frases_clave = [
        "LABORATORIO 12",
        "SIGC-CUSCO",
        "San Jerónimo",
        "Choquenaira Quispe",
        "Yaranga Achahui",
        "Ccama Enriquez",
        "133962",
        "103179",
        "210921",
        "PAR-01",
        "PAR-08",
        "FormularioCurso.vue",
        "ESLint",
        "SonarQube",
        "PHPStan",
        "PASSED",
    ]
    joined_lower = joined.lower()
    faltantes = [frase for frase in frases_clave if frase.lower() not in joined_lower]
    assert not faltantes, f"Frases o codigos clave ausentes en PDF: {faltantes}"
    assert total_images >= 8, (
        f"Se esperaban >= 8 imagenes embebidas en el PDF, encontradas {total_images}"
    )

    doc.close()
    res = {
        "paginas": num_pages,
        "imagenes_embebidas": total_images,
        "tamano_kb": round(PDF_PATH.stat().st_size / 1024, 1),
        "referencias_rotas": ocurrencias_qq,
    }
    if render_dir is not None:
        res["paginas_renderizadas_150dpi"] = len(list(render_dir.glob("page_*.png")))
    return res


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Verifica integralmente los entregables del Laboratorio 12 (SIGC-CUSCO)."
    )
    parser.add_argument(
        "--render",
        action="store_true",
        help="Renderiza todas las paginas de latex/main.pdf a PNG (150 DPI) en scripts/_preview_pdf/.",
    )
    args = parser.parse_args()

    datos_lab12.validar()
    res_datos = {
        "archivos_antes": datos_lab12.ANTES["total_files"],
        "archivos_despues": datos_lab12.DESPUES["total_files"],
        "loc_antes": datos_lab12.ANTES["total_loc"],
        "loc_despues": datos_lab12.DESPUES["total_loc"],
        "reduccion_duplicacion_pct": datos_lab12.COMPARATIVA["delta_duplicated_lines_pct"],
        "reduccion_deuda_sqale_pct": datos_lab12.COMPARATIVA["delta_sqale_debt_pct"],
        "quality_gate": datos_lab12.DESPUES["quality_gate"],
    }

    for img in EXPECTED_IMAGES:
        ruta_img = IMG_DIR / img
        assert ruta_img.is_file() and ruta_img.stat().st_size > 1000, (
            f"Imagen faltante o vacia: {ruta_img}"
        )

    res_codigo = verificar_codigo()
    res_evidencias = verificar_herramientas_y_evidencias()
    render_dir = ROOT / "scripts" / "_preview_pdf" if args.render else None
    res_pdf = verificar_pdf(render_dir=render_dir)

    report = {
        "estado": "OK",
        "datos": res_datos,
        "imagenes_verificadas": len(EXPECTED_IMAGES),
        "codigo": res_codigo,
        "herramientas_y_evidencias": res_evidencias,
        "pdf": res_pdf,
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
