"""Auditoria integral automatizada de los entregables del Laboratorio 11 (SIGC-CUSCO).

Verifica:
1. Consistencia aritmetica de scripts/datos_lab11.py.
2. Libro Excel (excel/Burndown_SIGC_CUSCO_Sprint6.xlsx): 5 hojas, formulas vivas,
   valores cacheados, 0 errores (#REF!, #VALUE!, #NAME?, #DIV/0!, #N/A, #NUM!),
   4 graficos nativos y resultados clave.
3. Informe PDF compilado (latex/main.pdf): numero de paginas, texto clave,
   presencia de todas las imagenes embebidas y ausencia de marcadores rotos (??).
4. Renderizado de todas las paginas de latex/main.pdf a PNG temporales en
   scripts/_preview_pdf/ para inspeccion visual directa si se solicita (--render).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import openpyxl
import pymupdf

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import datos_lab11  # noqa: E402


EXCEL_PATH = ROOT / "excel" / "Burndown_SIGC_CUSCO_Sprint6.xlsx"
PDF_PATH = ROOT / "latex" / "main.pdf"
VAL_JSON = ROOT / "excel" / "validacion_excel.json"
IMG_DIR = ROOT / "img"

EXPECTED_IMAGES = [
    "escudo.png",
    "fig1_patrones_burndown.png",
    "fig2_ejemplo_guia.png",
    "fig3_burndown_sprint6.png",
    "fig4_desviacion_sprint6.png",
    "fig5_velocidad_multisprint.png",
    "fig6_excel_burndown_real.png",
    "fig7_cortes_diarios_sprint6.png",
]


def verificar_excel() -> dict:
    assert EXCEL_PATH.exists(), f"No existe {EXCEL_PATH}"
    wb_f = openpyxl.load_workbook(EXCEL_PATH, data_only=False)
    wb_v = openpyxl.load_workbook(EXCEL_PATH, data_only=True)

    expected_sheets = [
        "Instrucciones",
        "Ejemplo Guia",
        "Backlog Sprint 6",
        "Burndown Sprint 6",
        "Historico Sprints",
    ]
    assert wb_f.sheetnames == expected_sheets, f"Hojas inesperadas: {wb_f.sheetnames}"

    total_formulas = 0
    total_charts = 0
    errores: list[str] = []

    for name in expected_sheets:
        ws_f = wb_f[name]
        ws_v = wb_v[name]
        total_charts += len(ws_f._charts)
        for row in ws_f.iter_rows():
            for cell in row:
                val_f = cell.value
                val_v = ws_v[cell.coordinate].value
                if isinstance(val_f, str) and val_f.startswith("="):
                    total_formulas += 1
                    permite_vacio = ',"")' in val_f or ',""' in val_f
                    if val_v is None and not permite_vacio:
                        errores.append(f"{name}!{cell.coordinate} sin cache ({val_f})")
                if ws_v[cell.coordinate].data_type == "e" or (
                    isinstance(val_v, str)
                    and val_v.startswith("#")
                    and val_v in {"#REF!", "#VALUE!", "#NAME?", "#DIV/0!", "#N/A", "#NUM!"}
                ):
                    errores.append(f"{name}!{cell.coordinate} error {val_v}")

    assert not errores, f"Errores en Excel: {errores[:10]}"
    assert total_formulas >= 200, f"Se esperaban >=200 formulas, encontradas {total_formulas}"
    assert total_charts == 4, f"Se esperaban 4 graficos nativos, encontrados {total_charts}"

    ws_b = wb_v["Burndown Sprint 6"]
    assert ws_b["B6"].value == 27
    assert ws_b["D18"].value == 32
    assert ws_b["E18"].value == 22
    assert ws_b["F18"].value == 10
    assert round(float(ws_b["H18"].value), 1) == -0.8
    assert ws_b["I18"].value == "En ritmo"
    assert ws_b["I19"].value == "Atrasado"
    assert ws_b["F22"].value == 0

    wb_f.close()
    wb_v.close()

    com_ok = False
    if VAL_JSON.exists():
        com_data = json.loads(VAL_JSON.read_text(encoding="utf-8-sig"))
        com_ok = com_data.get("estado_global") == "APROBADO"
        assert com_ok, f"validacion_excel.json no esta APROBADO: {com_data}"

    return {
        "hojas": len(expected_sheets),
        "formulas_vivas": total_formulas,
        "graficos_nativos": total_charts,
        "errores_formula": 0,
        "excel_com_aprobado": com_ok,
    }


def verificar_pdf(render_dir: Path | None = None) -> dict:
    assert PDF_PATH.exists(), f"No existe {PDF_PATH}"
    doc = pymupdf.open(PDF_PATH)
    num_pages = len(doc)
    assert num_pages >= 8, f"PDF muy corto: {num_pages} paginas"

    full_text = []
    total_images = 0
    for idx, page in enumerate(doc, start=1):
        txt = page.get_text("text")
        full_text.append(txt)
        total_images += len(page.get_images(full=True))
        if render_dir is not None:
            render_dir.mkdir(parents=True, exist_ok=True)
            pix = page.get_pixmap(dpi=150)
            pix.save(render_dir / f"page_{idx:02d}.png")

    joined = "\n".join(full_text)
    assert "??" not in joined, "Se detecto '??' (referencia indefinida) en el PDF"

    frases_clave = [
        "LABORATORIO 11",
        "BURNDOWN CHART",
        "SIGC-CUSCO",
        "San Jerónimo",
        "SC Sprint 6",
        "07/12/2026",
        "Choquenaira Quispe",
        "Yaranga Achahui",
        "Ccama Enriquez",
        "SC-26",
        "SC-44",
        "SC-16",
        "3e996df",
        "c1d7c2a",
        "actualizar_burndown.py",
        "221",
    ]
    joined_lower = joined.lower()
    faltantes = [f for f in frases_clave if f.lower() not in joined_lower]
    assert not faltantes, f"Frases clave ausentes en PDF: {faltantes}"
    assert total_images >= 8, f"Se esperaban >=8 imagenes embebidas, encontradas {total_images}"

    doc.close()
    return {
        "paginas": num_pages,
        "imagenes_embebidas": total_images,
        "tamano_kb": round(PDF_PATH.stat().st_size / 1024, 1),
        "referencias_rotas": 0,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Verifica los entregables de Laboratorio 11.")
    parser.add_argument("--render", action="store_true", help="Renderiza paginas del PDF para QA visual.")
    args = parser.parse_args()

    res_datos = datos_lab11.validar()
    for img in EXPECTED_IMAGES:
        p = IMG_DIR / img
        assert p.exists() and p.stat().st_size > 1000, f"Imagen faltante o vacia: {p}"

    res_excel = verificar_excel()
    render_dir = ROOT / "scripts" / "_preview_pdf" if args.render else None
    res_pdf = verificar_pdf(render_dir=render_dir)

    report = {
        "estado": "OK",
        "datos": res_datos,
        "imagenes_verificadas": len(EXPECTED_IMAGES),
        "excel": res_excel,
        "pdf": res_pdf,
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
