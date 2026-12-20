"""Convierte el libro calculado a valores para una entrega compatible con visores."""

from pathlib import Path

from openpyxl import load_workbook
from openpyxl.styles import Alignment
from openpyxl.workbook.properties import CalcProperties

BASE = Path(__file__).resolve().parents[1]
RUTA = BASE / "matriz" / "Matriz_de_Riesgos_SIGC_CUSCO.xlsx"


def preparar():
    libro = load_workbook(RUTA)
    resultados = load_workbook(RUTA, data_only=True)
    convertidas = 0
    for hoja in libro:
        hoja.sheet_view.showFormulas = False
        for fila in hoja:
            for celda in fila:
                valor = resultados[hoja.title][celda.coordinate]
                if valor.data_type == "e":
                    raise ValueError(f"Recalcular antes de entregar: {hoja.title}!{celda.coordinate}: {valor.value}")
                if celda.data_type == "f":
                    celda.value = valor.value
                    celda.number_format = "General"
                    convertidas += 1
    libro["Resumen"]["G10"] = (
        "Versión de entrega: resultados del corte del 23/11/2026. "
        "Los valores están calculados; este archivo no realiza recálculo automático."
    )
    libro["Matriz"]["A2"] = (
        "P e I: escala de 1 a 5. Puntaje = P × I. "
        "Si se modifica una valoración, deben actualizarse su puntaje, nivel y resumen."
    )
    libro["Indicadores"]["A2"] = (
        "Registrar mediciones comparables. Diferencia = seguimiento − línea base. "
        "Las columnas de resultados de esta versión se actualizan manualmente."
    )
    seguimiento = libro["Seguimiento"]
    seguimiento.column_dimensions["G"].width = 17
    seguimiento.column_dimensions["H"].width = 18
    seguimiento.row_dimensions[5].height = 44
    for celda in ("G5", "H5"):
        seguimiento[celda].alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    resumen = libro["Resumen"]
    resumen.column_dimensions["B"].width = 14
    resumen.column_dimensions["C"].width = 14
    for fila in range(5, 21):
        resumen.row_dimensions[fila].height = 25
    resumen.row_dimensions[10].height = 30
    libro.calculation = CalcProperties(calcMode="auto", fullCalcOnLoad=False)
    libro.save(RUTA)
    comprobacion = load_workbook(RUTA, data_only=False)
    assert not any(c.data_type in ("f", "e") for h in comprobacion for fila in h for c in fila)
    assert all(h.sheet_view.showFormulas is False for h in comprobacion)
    print(f"Libro compatible guardado. {convertidas} fórmulas convertidas a resultados visibles.")


if __name__ == "__main__":
    preparar()
