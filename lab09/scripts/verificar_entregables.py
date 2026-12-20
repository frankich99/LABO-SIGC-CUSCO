"""Comprueba el PDF final y el libro después del recálculo en Excel."""

import json
from pathlib import Path

from openpyxl import load_workbook
import pymupdf

from datos_lab9 import DESCRIPCIONES, IMPACTOS, INDICADORES, RIESGOS, nivel, validar
from crear_excel_riesgos import formula_nivel, formula_puntaje

BASE = Path(__file__).resolve().parents[1]
TEMP = Path.home() / "AppData" / "Local" / "Temp" / "opencode" / "lab09-pruebas-excel"


def verificar():
    validar()
    excel = BASE / "matriz" / "Matriz_de_Riesgos_SIGC_CUSCO.xlsx"
    formulas = load_workbook(excel, data_only=False)
    valores = load_workbook(excel, data_only=True)
    esperado = ["Resumen", "Escalas", "Matriz", "Seguimiento", "Impactos", "Indicadores"]
    assert formulas.sheetnames == esperado
    for fila, r in enumerate(RIESGOS, start=6):
        assert valores["Matriz"].cell(fila, 3).value == DESCRIPCIONES[r["id"]]
        if formulas["Matriz"].cell(fila, 6).data_type == "f":
            assert formulas["Matriz"].cell(fila, 6).value == formula_puntaje(fila, "D", "E")
            assert formulas["Matriz"].cell(fila, 7).value == formula_nivel(f"F{fila}")
        assert valores["Matriz"].cell(fila, 6).value == r["p"]*r["i"]
        assert valores["Matriz"].cell(fila, 7).value == nivel(r["p"]*r["i"])
        assert valores["Seguimiento"].cell(fila, 7).value == r["pr"]*r["ir"]
        assert valores["Seguimiento"].cell(fila, 8).value == nivel(r["pr"]*r["ir"])
        assert valores["Seguimiento"].cell(fila, 9).value == "Pendiente"
    for hoja in formulas:
        for fila in hoja:
            for celda in fila:
                assert valores[hoja.title][celda.coordinate].data_type != "e", celda.coordinate
    assert valores["Resumen"]["B10"].value == 22
    assert valores["Resumen"]["C10"].value == 22
    assert valores["Resumen"]["K7"].value == 0
    assert valores["Resumen"]["K8"].value == 0
    assert sum(valores["Resumen"].cell(fila, col).value
               for fila in range(14, 21) for col in range(2, 6)) == 22
    assert sum(valores["Resumen"].cell(fila, col).value
               for fila in range(14, 19) for col in range(8, 13)) == 22
    for fila in range(6, 14):
        assert valores["Indicadores"].cell(fila, 7).value is None
        assert valores["Indicadores"].cell(fila, 8).value is None
        assert valores["Indicadores"].cell(fila, 10).value == "Sin medir"
    pdf = BASE / "latex" / "main.pdf"
    documento = pymupdf.open(pdf)
    texto = "\n".join(pagina.get_text() for pagina in documento)
    assert len(documento) <= 22
    assert all(r["id"] in texto for r in RIESGOS)
    assert all(codigo in texto for codigo, *_ in IMPACTOS)
    assert "016-2024-JUS" in texto
    assert "cajainfo" not in texto and "scripts/" not in texto and ".tex" not in texto
    assert len(documento[-1].get_images()) >= 1
    assert len(documento[-2].get_images()) >= 1
    permitidos = {BASE / "Lab 9 ING. DE SOFTWARE ok.pdf", pdf}
    pdfs = set(BASE.rglob("*.pdf"))
    assert pdfs == permitidos, sorted(str(p) for p in pdfs - permitidos)
    assert len(list(BASE.rglob("*.xlsx"))) == 1
    motor = json.loads((TEMP / "resultado.json").read_text(encoding="utf-8-sig"))
    resultado = {
        "pdf": "latex/main.pdf", "paginas": len(documento),
        "excel": "matriz/Matriz_de_Riesgos_SIGC_CUSCO.xlsx",
        "modo_excel": "Compatible: valores calculados" if formulas["Matriz"]["F6"].data_type != "f" else "Fórmulas",
        "riesgos": 22, "preguntas": len(IMPACTOS), "indicadores": len(INDICADORES),
        "hojas": esperado, "motor_de_calculo": motor["motor"],
        "pruebas_reales_excel": motor["pruebas"], "resultado": "Correcto",
    }
    TEMP.mkdir(exist_ok=True)
    (TEMP / "verificacion_final.json").write_text(
        json.dumps(resultado, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(resultado, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    verificar()
