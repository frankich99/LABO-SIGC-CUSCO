"""Genera el único libro Excel del laboratorio."""

from pathlib import Path

import xlsxwriter

from datos_lab9 import (
    CATEGORIAS, COLORES, DESCRIPCIONES, FUENTES, IMPACTO, IMPACTOS,
    INDICADORES, NIVELES, PROBABILIDAD, RIESGOS, nivel, validar,
)

BASE = Path(__file__).resolve().parents[1]
SALIDA = BASE / "matriz" / "Matriz_de_Riesgos_SIGC_CUSCO.xlsx"
PRIMERA, ULTIMA = 6, 5 + len(RIESGOS)


def formula_puntaje(fila, p, i):
    a, b = f"{p}{fila}", f"{i}{fila}"
    return (
        f'=IF($A{fila}="","",IF(COUNT({a}:{b})<>2,"",'
        f'IF(OR({a}<1,{a}>5,{b}<1,{b}>5,MOD({a},1)<>0,MOD({b},1)<>0),'
        f'"Revisar",{a}*{b})))'
    )


def formula_nivel(celda):
    return (
        f'=IF(ISNUMBER({celda}),IF({celda}>=15,"Crítico",'
        f'IF({celda}>=10,"Alto",IF({celda}>=5,"Medio","Bajo"))),'
        f'IF({celda}="","","Revisar"))'
    )


def crear_excel():
    conteo = validar()
    SALIDA.parent.mkdir(exist_ok=True)
    wb = xlsxwriter.Workbook(SALIDA)
    wb.set_calc_mode("auto")
    wb.set_properties({
        "title": "Laboratorio 09 - Gestión de riesgos del SIGC-CUSCO",
        "subject": "Municipalidad Distrital de San Jerónimo",
        "author": "Choquenaira Quispe; Yaranga Achahui; Ccama Enriquez",
    })
    estilo = {"font_name": "Calibri", "font_size": 11, "text_wrap": True,
              "valign": "top", "border": 1, "border_color": "#D5D8DC"}
    f = {
        "texto": wb.add_format(estilo),
        "centro": wb.add_format({**estilo, "align": "center", "valign": "vcenter"}),
        "entrada": wb.add_format({**estilo, "bg_color": "#FFFDEB", "align": "center"}),
        "formula": wb.add_format({**estilo, "bg_color": "#F2F2F2", "align": "center"}),
        "cabecera": wb.add_format({**estilo, "bold": True, "bg_color": "#E4E7EB",
                                   "valign": "vcenter", "align": "center"}),
        "titulo": wb.add_format({"font_name": "Calibri", "font_size": 16, "bold": True}),
        "nota": wb.add_format({"font_name": "Calibri", "font_size": 11,
                              "text_wrap": True, "valign": "vcenter"}),
        "fecha": wb.add_format({**estilo, "num_format": "dd/mm/yyyy", "bg_color": "#FFFDEB"}),
    }
    colores = {n: wb.add_format({"bg_color": c, "font_color": "#202020"})
               for n, c in COLORES.items()}

    def hoja(nombre, titulo, nota, anchos, headers=None, alto=75):
        ws = wb.add_worksheet(nombre)
        ws.hide_gridlines(2)
        for columna, ancho in enumerate(anchos):
            ws.set_column(columna, columna, ancho, f["texto"])
        ws.merge_range(0, 0, 0, len(anchos)-1, titulo, f["titulo"])
        ws.merge_range(1, 0, 2, len(anchos)-1, nota, f["nota"])
        ws.set_row(0, 30)
        ws.set_row(1, 20)
        ws.set_row(2, 20)
        ws.set_row(3, 10)
        ws.set_default_row(alto)
        ws.set_zoom(85 if nombre in ("Matriz", "Seguimiento") else 90)
        ws.set_landscape()
        ws.set_paper(8 if nombre in ("Matriz", "Seguimiento", "Impactos", "Indicadores") else 9)
        ws.fit_to_pages(1, 0)
        ws.set_margins(0.25, 0.25, 0.4, 0.4)
        ws.set_header("&LSIGC-CUSCO - MDSJ&R23/11/2026")
        ws.set_footer("&LPágina &P de &N")
        if headers:
            ws.write_row(4, 0, headers, f["cabecera"])
            ws.set_row(4, 36)
            ws.freeze_panes(5, 2 if nombre in ("Matriz", "Seguimiento") else 1)
            ws.repeat_rows(0, 4)
        return ws

    def tabla(ws, headers, filas, alto):
        for row, valores in enumerate(filas, start=5):
            ws.set_row(row, alto)
            for col, valor in enumerate(valores):
                ws.write(row, col, valor, f["texto"])
        ws.add_table(4, 0, 4 + len(filas), len(headers)-1, {
            "style": "Table Style Light 1",
            "banded_rows": False,
            "columns": [{"header": h, "header_format": f["cabecera"]} for h in headers],
        })
        ws.print_area(0, 0, 4 + len(filas), len(headers)-1)

    def validacion_pi(ws, rango):
        ws.data_validation(rango, {
            "validate": "integer", "criteria": "between", "minimum": 1, "maximum": 5,
            "ignore_blank": True, "show_error": True, "error_type": "stop",
            "input_title": "Escala de 1 a 5", "input_message": "Ingrese un entero. Consulte la hoja Escalas.",
            "error_title": "Valor no válido", "error_message": "Solo se permiten enteros de 1 a 5.",
        })

    def semaforo(ws, puntaje, nivel_col):
        for n, minimo, maximo in [("Bajo", 1, 4), ("Medio", 5, 9),
                                  ("Alto", 10, 14), ("Crítico", 15, 25)]:
            ws.conditional_format(f"{puntaje}{PRIMERA}:{puntaje}{ULTIMA}", {
                "type": "cell", "criteria": "between", "minimum": minimo,
                "maximum": maximo, "format": colores[n],
            })
            ws.conditional_format(f"{nivel_col}{PRIMERA}:{nivel_col}{ULTIMA}", {
                "type": "cell", "criteria": "equal to", "value": f'"{n}"', "format": colores[n],
            })

    resumen = hoja("Resumen", "LABORATORIO 09 - GESTIÓN DE RIESGOS",
                   "Sistema Integral de Gestión de Capacitaciones - Municipalidad Distrital de San Jerónimo. "
                   "Equipo: Franklin Choquenaira, Aldo Yaranga y Carolay Ccama.",
                   [25, 12, 12, 12, 12, 3, 24, 12, 12, 12, 12, 12], alto=24)
    resumen.write_row("A5", ["Nivel", "Inicial", "Objetivo"], f["cabecera"])
    objetivo = {n: sum(nivel(r["pr"]*r["ir"]) == n for r in RIESGOS) for n in NIVELES}
    for row, n in enumerate(NIVELES, start=5):
        resumen.write(row, 0, n, f["texto"])
        resumen.write_formula(row, 1, f'=COUNTIF(Matriz!$G${PRIMERA}:$G${ULTIMA},A{row+1})',
                              f["formula"], conteo[n])
        resumen.write_formula(row, 2, f'=COUNTIF(Seguimiento!$H${PRIMERA}:$H${ULTIMA},A{row+1})',
                              f["formula"], objetivo[n])
    resumen.write("A10", "Total clasificado", f["cabecera"])
    resumen.write_formula("B10", "=SUM(B6:B9)", f["formula"], len(RIESGOS))
    resumen.write_formula("C10", "=SUM(C6:C9)", f["formula"], len(RIESGOS))
    resumen.merge_range("G5:J5", "Control de datos", f["cabecera"])
    resumen.merge_range("G6:J6", "Riesgos registrados", f["texto"])
    resumen.write_formula("K6", f"=COUNTA(Matriz!A{PRIMERA}:A{ULTIMA})", f["formula"], len(RIESGOS))
    resumen.merge_range("G7:J7", "Valoraciones iniciales por completar", f["texto"])
    resumen.write_formula("K7", f"=COUNTA(Matriz!A{PRIMERA}:A{ULTIMA})-COUNT(Matriz!F{PRIMERA}:F{ULTIMA})",
                          f["formula"], 0)
    resumen.merge_range("G8:J8", "Objetivos por completar", f["texto"])
    resumen.write_formula("K8", f"=COUNTA(Seguimiento!A{PRIMERA}:A{ULTIMA})-COUNT(Seguimiento!G{PRIMERA}:G{ULTIMA})",
                          f["formula"], 0)
    resumen.merge_range("G10:L11", "Celdas amarillas: datos editables. Celdas grises: resultados. "
                        "El objetivo residual se verifica después de aplicar las medidas; no equivale a un riesgo cerrado.", f["nota"])
    resumen.write_row("A13", ["Categoría"] + NIVELES, f["cabecera"])
    for row, cat in enumerate(CATEGORIAS, start=13):
        resumen.write(row, 0, cat, f["texto"])
        for col, n in enumerate(NIVELES, start=1):
            letra = xlsxwriter.utility.xl_col_to_name(col)
            valor = sum(r["categoria"] == cat and nivel(r["p"]*r["i"]) == n for r in RIESGOS)
            formula = f'=COUNTIFS(Matriz!$B${PRIMERA}:$B${ULTIMA},$A{row+1},Matriz!$G${PRIMERA}:$G${ULTIMA},{letra}$13)'
            resumen.write_formula(row, col, formula, f["formula"], valor)
    resumen.write_row("G13", ["P / I", 1, 2, 3, 4, 5], f["cabecera"])
    for row, p in enumerate(range(5, 0, -1), start=13):
        resumen.write(row, 6, p, f["cabecera"])
        for col, impacto in enumerate(range(1, 6), start=7):
            letra = xlsxwriter.utility.xl_col_to_name(col)
            valor = sum(r["p"] == p and r["i"] == impacto for r in RIESGOS)
            formula = f'=COUNTIFS(Matriz!$D${PRIMERA}:$D${ULTIMA},$G{row+1},Matriz!$E${PRIMERA}:$E${ULTIMA},{letra}$13)'
            resumen.write_formula(row, col, formula, f["formula"], valor)
    resumen.merge_range("G20:L21", "La cuadrícula cuenta riesgos por probabilidad e impacto. "
                        "Si faltan datos, la fila no se clasifica como riesgo bajo.", f["nota"])
    grafico = wb.add_chart({"type": "column"})
    grafico.add_series({
        "name": "Riesgos iniciales", "categories": ["Resumen", 5, 0, 8, 0],
        "values": ["Resumen", 5, 1, 8, 1], "fill": {"color": "#777777"},
        "border": {"none": True}, "data_labels": {"value": True},
    })
    grafico.set_title({"name": "Riesgos por nivel"})
    grafico.set_y_axis({"name": "Cantidad", "major_unit": 1, "min": 0})
    grafico.set_legend({"none": True})
    grafico.set_size({"width": 780, "height": 310})
    resumen.insert_chart("A24", grafico)
    resumen.print_area("A1:L41")
    resumen.fit_to_pages(1, 1)

    escalas = hoja("Escalas", "CRITERIOS DE VALORACIÓN",
                   "Horizonte: próximo mes de construcción y prueba piloto. Puntaje = P × I. "
                   "Se valora el mayor impacto aplicable; las puntuaciones se revisan al cambiar las condiciones.",
                   [10, 26, 105], ["Valor", "Probabilidad", "Criterio"], alto=40)
    for row, valores in enumerate(PROBABILIDAD, start=5):
        escalas.write_row(row, 0, valores, f["texto"])
    escalas.write_row("A12", ["Valor", "Impacto", "Consecuencia"], f["cabecera"])
    for row, valores in enumerate(IMPACTO, start=12):
        escalas.write_row(row, 0, valores, f["texto"])
    escalas.write_row("A19", ["Puntaje", "Nivel", "Acción"], f["cabecera"])
    for row, valores in enumerate([
        ("1–4", "Bajo", "Vigilar y revisar en el siguiente ciclo."),
        ("5–9", "Medio", "Programar medidas preventivas y asignar responsable."),
        ("10–14", "Alto", "Priorizar medidas y verificarlas antes del piloto."),
        ("15–25", "Crítico", "Escalar y no liberar el proceso afectado sin un control aceptado."),
    ], start=19):
        escalas.write_row(row, 0, valores, f["texto"])
    escalas.merge_range("A25:C26", "Un impacto 5 requiere revisión institucional aunque disminuya la probabilidad. "
                        "Estrategias: evitar el proceso no habilitado, mitigar la exposición, transferir mediante acuerdo o aceptar con seguimiento.", f["nota"])
    escalas.print_area("A1:C26")
    escalas.fit_to_pages(1, 1)

    headers = ["ID", "Categoría", "Riesgo", "P", "I", "Puntaje", "Nivel", "Mitigación"]
    matriz = hoja("Matriz", "MATRIZ DE RIESGOS - SIGC-CUSCO / MDSJ",
                  "P e I: enteros de 1 a 5. Las celdas vacías o inválidas no se clasifican. "
                  "Las medidas integran el plan de trabajo, no un cierre ya verificado.",
                  [12, 18, 65, 7, 7, 10, 13, 75], headers)
    filas = [[r["id"], r["categoria"], DESCRIPCIONES[r["id"]], r["p"], r["i"], None, None, r["mitigacion"]] for r in RIESGOS]
    tabla(matriz, headers, filas, 78)
    fuentes = {id: nombre for id, _, nombre, _, _ in FUENTES}
    for row, r in enumerate(RIESGOS, start=5):
        er = row+1
        matriz.write_number(row, 3, r["p"], f["entrada"])
        matriz.write_number(row, 4, r["i"], f["entrada"])
        matriz.write_formula(row, 5, formula_puntaje(er, "D", "E"), f["formula"], r["p"]*r["i"])
        matriz.write_formula(row, 6, formula_nivel(f"F{er}"), f["formula"], nivel(r["p"]*r["i"]))
        matriz.write_comment(row, 2, f'Causa: {r["causa"]}\nConsecuencia: {r["consecuencia"]}\n'
                              f'Fuente: {"; ".join(fuentes[id] for id in r["fuentes"])}\n'
                              f'Historia relacionada: {r["historias"]}', {"x_scale": 2, "y_scale": 2})
        matriz.write_comment(row, 3, r["justificacion"], {"x_scale": 2, "y_scale": 1.5})
    validacion_pi(matriz, f"D{PRIMERA}:E{ULTIMA}")
    semaforo(matriz, "F", "G")

    headers = ["ID", "Responsable", "Alerta y frecuencia", "Contingencia", "P objetivo",
               "I objetivo", "Puntaje objetivo", "Nivel objetivo", "Estado", "Verificación requerida", "Fecha de revisión"]
    seguimiento = hoja("Seguimiento", "PLAN DE RESPUESTA Y REVISIÓN",
                       "El objetivo residual es una estimación posterior al control. "
                       "Registrar fecha y evidencia antes de cambiar el estado a Verificado.",
                       [12, 27, 42, 43, 9, 9, 11, 13, 17, 48, 16], headers)
    filas = [[r["id"], r["responsable"], r["disparador"] + " Frecuencia: " + r["frecuencia"] + ".",
              r["contingencia"], r["pr"], r["ir"], None, None, "Pendiente", r["cierre"], None] for r in RIESGOS]
    tabla(seguimiento, headers, filas, 94)
    for row, r in enumerate(RIESGOS, start=5):
        er = row+1
        seguimiento.write_number(row, 4, r["pr"], f["entrada"])
        seguimiento.write_number(row, 5, r["ir"], f["entrada"])
        seguimiento.write_formula(row, 6, formula_puntaje(er, "E", "F"), f["formula"], r["pr"]*r["ir"])
        seguimiento.write_formula(row, 7, formula_nivel(f"G{er}"), f["formula"], nivel(r["pr"]*r["ir"]))
        seguimiento.write(row, 8, "Pendiente", f["entrada"])
        seguimiento.write_blank(row, 10, None, f["fecha"])
        seguimiento.write_comment(row, 9, "Control observado: " + r["control"] + "\nPlazo: " + r["plazo"])
    validacion_pi(seguimiento, f"E{PRIMERA}:F{ULTIMA}")
    seguimiento.data_validation(f"I{PRIMERA}:I{ULTIMA}", {
        "validate": "list", "source": ["Pendiente", "En curso", "Verificado", "Aceptado"],
        "error_title": "Estado no válido", "error_message": "Seleccione un estado de la lista.",
    })
    seguimiento.data_validation(f"K{PRIMERA}:K{ULTIMA}", {
        "validate": "date", "criteria": "between",
        "minimum": "=DATE(2026,1,1)", "maximum": "=DATE(2035,12,31)",
    })
    semaforo(seguimiento, "G", "H")

    headers = ["Código", "Dimensión", "Pregunta", "Respuesta", "Condición o efecto negativo", "Riesgos relacionados"]
    impactos = hoja("Impactos", "IMPACTO SOCIAL, ECONÓMICO Y AMBIENTAL",
                    "Análisis de las trece preguntas aplicado al sistema de capacitaciones de MDSJ.",
                    [10, 16, 47, 79, 55, 25], headers)
    tabla(impactos, headers, IMPACTOS, 76)

    headers = ["ID", "Indicador", "Método y fuente", "Unidad", "Frecuencia", "Responsable",
               "Línea base", "Seguimiento", "Diferencia", "Registro"]
    indicadores = hoja("Indicadores", "MEDICIÓN DE IMPACTOS",
                       "Ingresar datos comparables. Diferencia = seguimiento − línea base. "
                       "Una disminución es favorable para tiempo, costo, papel y energía; no para todos los indicadores.",
                       [11, 40, 80, 17, 20, 23, 14, 14, 14, 19], headers)
    filas = [[id, nombre, metodo + ". Fuente: " + fuente, unidad, frecuencia, responsable,
              None, None, None, None] for id, dim, nombre, metodo, unidad, fuente, frecuencia, responsable in INDICADORES]
    tabla(indicadores, headers, filas, 92)
    for row, indicador in enumerate(INDICADORES, start=5):
        er = row+1
        indicadores.write_blank(row, 6, None, f["entrada"])
        indicadores.write_blank(row, 7, None, f["entrada"])
        indicadores.write_formula(row, 8, f'=IF(COUNT(G{er}:H{er})=2,H{er}-G{er},"")', f["formula"], "")
        indicadores.write_formula(row, 9, f'=IF(COUNT(G{er}:H{er})=2,"Registrado",IF(COUNTA(G{er}:H{er})=0,"Sin medir","Incompleto"))',
                                   f["formula"], "Sin medir")
        validacion = {"validate": "decimal", "criteria": ">=", "value": 0,
                      "ignore_blank": True, "error_title": "Dato no válido",
                      "error_message": "Ingrese un número no negativo."}
        if indicador[4] == "%":
            validacion = {**validacion, "criteria": "between", "minimum": 0, "maximum": 100,
                          "error_message": "Ingrese un porcentaje entre 0 y 100."}
            validacion.pop("value", None)
        indicadores.data_validation(row, 6, row, 7, validacion)
    wb.close()
    print(f"Libro generado: {SALIDA}\n22 riesgos; seis hojas; fórmulas con control de entradas vacías e inválidas.")


if __name__ == "__main__":
    crear_excel()
