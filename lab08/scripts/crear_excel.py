"""
Laboratorio 08 - Genera burndown/Burndown_SIGC_CUSCO_Sprint5.xlsx (tracker con fórmulas y gráficos nativos).
Uso: python scripts/crear_excel.py   (desde la carpeta lab08)
"""
import csv
from datetime import date
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.chart.shapes import GraphicalProperties
from openpyxl.drawing.line import LineProperties
from openpyxl.comments import Comment
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

BASE = Path(__file__).resolve().parent.parent
D = BASE / "burndown"
OUT = D / "Burndown_SIGC_CUSCO_Sprint5.xlsx"

F = "Arial"
AZUL_IN = Font(name=F, color="0000FF")
NEGRO = Font(name=F)
NEG_B = Font(name=F, bold=True)
VERDE_LINK = Font(name=F, color="008000")
HDR = Font(name=F, bold=True, color="FFFFFF")
HDR_FILL = PatternFill("solid", fgColor="14416E")
AMARILLO = PatternFill("solid", fgColor="FFFF00")
GRIS = PatternFill("solid", fgColor="F3F4F6")
fino = Side(style="thin", color="D0D5DD")
BORDE = Border(left=fino, right=fino, top=fino, bottom=fino)
WRAP = Alignment(wrap_text=True, vertical="top")
CENTRO = Alignment(horizontal="center", vertical="center")


def leer(n):
    with open(D / n, encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def cabecera(ws, fila, textos, anchos=None):
    for j, t in enumerate(textos, 1):
        c = ws.cell(fila, j, t)
        c.font, c.fill, c.alignment, c.border = HDR, HDR_FILL, Alignment(wrap_text=True, horizontal="center", vertical="center"), BORDE
    if anchos:
        for j, w in enumerate(anchos, 1):
            ws.column_dimensions[get_column_letter(j)].width = w


wb = Workbook()

# ------------------------------------------------------------------ Instrucciones
ws0 = wb.active
ws0.title = "Instrucciones"
ws0.column_dimensions["A"].width = 4
ws0.column_dimensions["B"].width = 110
lineas = [
    ("Burndown Chart - SIGC-CUSCO | Laboratorio 08 - Ingeniería de Software I (UNSAAC)", NEG_B),
    ("", NEGRO),
    ("Leyenda de celdas", NEG_B),
    ("Texto azul = dato de entrada que el equipo edita.  Texto negro = fórmula (no editar).  Texto verde = vínculo a otra hoja.", NEGRO),
    ("Relleno amarillo = celda que se actualiza en cada Daily Scrum.", NEGRO),
    ("", NEGRO),
    ("Cómo actualizar el gráfico cada día (Trabajo extra)", NEG_B),
    ("1. Al cerrar una historia en Jira (estado «Listo»), escribir en la hoja 'Backlog Sprint 5' el número de día en la columna «Día terminado».", NEGRO),
    ("2. Si una historia se re-estima o se agrega al sprint, registrar la diferencia de SP en 'Burndown' > «Cambio de alcance» del día correspondiente y actualizar «SP finales».", NEGRO),
    ("3. Escribir en «Evento / Daily» el resumen del Daily (bloqueos, decisiones). Las columnas de restantes, ideal y desviación se recalculan solas.", NEGRO),
    ("4. Revisar la columna «Semáforo»: si la desviación supera el umbral (20 % del compromiso) dos días seguidos, el equipo aplica swarming o renegocia alcance con el PO.", NEGRO),
    ("", NEGRO),
    ("Origen de los datos", NEG_B),
    ("Sprint 4: exportado de Jira Software (tablero SC, sprint 283) el 16-nov-2026. Datos reales.", NEGRO),
    ("Sprint 5: Día 0 = compromiso real tomado del backlog de Jira; Días 1-10 = escenario SIMULADO para el laboratorio. Reemplazar con los datos reales a medida que avance el sprint.", NEGRO),
]
for i, (t, f) in enumerate(lineas, 2):
    c = ws0.cell(i, 2, t)
    c.font = f
    c.alignment = Alignment(wrap_text=True)
ws0["B6"].fill = AMARILLO

# ------------------------------------------------------------------ Backlog Sprint 5
ws1 = wb.create_sheet("Backlog Sprint 5")
cab = ["Clave", "Historia", "Resumen", "Responsable", "SP planificados", "SP finales", "Día terminado", "Estado"]
cabecera(ws1, 1, cab, [9, 10, 52, 30, 13, 11, 13, 14])
backlog = leer("sprint5_backlog.csv")
for i, r in enumerate(backlog, 2):
    vals = [r["clave"], r["historia"], r["resumen"], r["responsable"], int(r["sp_planificados"]),
            int(r["sp_finales"]), int(r["dia_terminado"]) if r["dia_terminado"] else None]
    for j, v in enumerate(vals, 1):
        c = ws1.cell(i, j, v)
        c.font, c.border = AZUL_IN, BORDE
        if j >= 5:
            c.alignment = CENTRO
    ws1.cell(i, 7).fill = AMARILLO
    c = ws1.cell(i, 8, f'=IF(G{i}="","Pendiente","Listo")')
    c.font, c.border, c.alignment = NEGRO, BORDE, CENTRO
ult = 1 + len(backlog)
tot = ult + 1
ws1.cell(tot, 4, "Total").font = NEG_B
for col in "EF":
    c = ws1[f"{col}{tot}"]
    c.value = f"=SUM({col}2:{col}{ult})"
    c.font, c.alignment = NEG_B, CENTRO
ws1[f"D{tot+1}"] = "SP terminados"
ws1[f"F{tot+1}"] = f'=SUMIFS(F2:F{ult},H2:H{ult},"Listo")'
ws1[f"D{tot+2}"] = "% de cumplimiento (terminado / alcance final)"
ws1[f"F{tot+2}"] = f"=IF(F{tot}=0,0,F{tot+1}/F{tot})"
ws1[f"F{tot+2}"].number_format = "0.0%"
for rr in (tot + 1, tot + 2):
    ws1[f"D{rr}"].font = NEGRO
    ws1[f"F{rr}"].font = NEG_B
    ws1[f"F{rr}"].alignment = CENTRO
ws1["G1"].comment = Comment("Día del sprint en que la historia pasó a «Listo» en Jira. Vacío = no terminada.", "SIGC-CUSCO")
ws1["F1"].comment = Comment("SC-35 se re-estimó de 5 a 8 SP el Día 4 (firma digital). La diferencia se registra como cambio de alcance en la hoja Burndown.", "SIGC-CUSCO")
ws1.freeze_panes = "A2"

# ------------------------------------------------------------------ Burndown
ws = wb.create_sheet("Burndown")
ws["A1"] = "Burndown Chart - SC Sprint 5 (SIGC-CUSCO)"
ws["A1"].font = Font(name=F, bold=True, size=13)
params = [
    ("Inicio del sprint", date(2026, 11, 16), "dd-mmm-yyyy", AZUL_IN),
    ("Duración (días hábiles)", 10, "0", AZUL_IN),
    ("Compromiso inicial (SP)", f"='Backlog Sprint 5'!E{tot}", "0", VERDE_LINK),
    ("Umbral de alerta (% del compromiso)", 0.2, "0%", AZUL_IN),
    ("Umbral de alerta (SP)", "=B5*B6", "0.0", NEGRO),
    ("Ritmo ideal (SP por día)", "=B5/B4", "0.0", NEGRO),
]
for i, (lab, val, fmt, font) in enumerate(params, 3):
    ws.cell(i, 1, lab).font = NEGRO
    c = ws.cell(i, 2, val)
    c.font, c.number_format, c.border = font, fmt, BORDE
ws["B6"].comment = Comment("Supuesto del equipo: una desviación mayor al 20 % del compromiso se considera crítica.", "SIGC-CUSCO")

H = 10  # fila de cabecera de la tabla
cab = ["Día", "Fecha", "Cambio de alcance (SP)", "Alcance acumulado (SP)", "SP terminados (acum.)",
       "SP restantes (real)", "Línea ideal (SP)", "Desviación (real - ideal)", "Semáforo", "Fuente", "Evento / Daily"]
ws.row_dimensions[H].height = 45
cabecera(ws, H, cab, [36, 13, 13, 13, 13, 12, 12, 13, 12, 12, 70])
seg = leer("sprint5_seguimiento_diario.csv")
BL = "'Backlog Sprint 5'"
for k, r in enumerate(seg):
    i = H + 1 + k
    ws.cell(i, 1, int(r["dia"])).font = AZUL_IN
    ws.cell(i, 2, f"=IF(A{i}=0,$B$3,WORKDAY($B$3,A{i}-1))").number_format = "dd-mmm"
    c = ws.cell(i, 3, int(r["cambio_alcance"]))
    c.font, c.fill = AZUL_IN, AMARILLO
    ws.cell(i, 4, f"=$B$5+SUM($C${H+1}:C{i})")
    ws.cell(i, 5, f'=SUMIFS({BL}!$F$2:$F${ult},{BL}!$G$2:$G${ult},"<="&A{i})')
    ws.cell(i, 6, f"=D{i}-E{i}")
    ws.cell(i, 7, f"=$B$5*(1-A{i}/$B$4)").number_format = "0.0"
    ws.cell(i, 8, f"=F{i}-G{i}").number_format = "+0.0;-0.0;0.0"
    ws.cell(i, 9, f'=IF(H{i}>$B$7,"Crítico",IF(H{i}>0,"Atrasado","En ritmo"))')
    ws.cell(i, 10, r["fuente"]).font = AZUL_IN
    c = ws.cell(i, 11, r["evento"])
    c.font, c.fill = AZUL_IN, AMARILLO
    for j in range(1, 12):
        cc = ws.cell(i, j)
        cc.border = BORDE
        if j < 11:
            cc.alignment = CENTRO
        if cc.font.color is None or cc.font.color.rgb in (None, "FF000000"):
            if not (j in (1, 3, 10, 11)):
                cc.font = NEGRO
ultb = H + len(seg)
ws.conditional_formatting.add(f"I{H+1}:I{ultb}", CellIsRule(operator="equal", formula=['"Crítico"'], fill=PatternFill("solid", fgColor="FDE2E2"), font=Font(name=F, color="B91C1C", bold=True)))
ws.conditional_formatting.add(f"I{H+1}:I{ultb}", CellIsRule(operator="equal", formula=['"Atrasado"'], fill=PatternFill("solid", fgColor="FEF3C7"), font=Font(name=F, color="B45309")))
ws.conditional_formatting.add(f"I{H+1}:I{ultb}", CellIsRule(operator="equal", formula=['"En ritmo"'], fill=PatternFill("solid", fgColor="DCF5E6"), font=Font(name=F, color="166534")))

# resumen
R = ultb + 2
resumen = [
    ("Velocidad del sprint (SP terminados)", f"=E{ultb}", "0"),
    ("Alcance final (SP)", f"=D{ultb}", "0"),
    ("SP no terminados", f"=F{ultb}", "0"),
    ("Desviación máxima (SP)", f"=MAX(H{H+1}:H{ultb})", "+0.0;-0.0;0.0"),
    ("Día de la desviación máxima", f"=INDEX(A{H+1}:A{ultb},MATCH(MAX(H{H+1}:H{ultb}),H{H+1}:H{ultb},0))", "0"),
    ("Días en estado crítico", f'=COUNTIF(I{H+1}:I{ultb},"Crítico")', "0"),
    ("Cumplimiento del compromiso inicial", f"=E{ultb}/B5", "0.0%"),
]
ws.cell(R, 1, "Resumen del sprint").font = NEG_B
for k, (lab, f, fmt) in enumerate(resumen, 1):
    ws.cell(R + k, 1, lab).font = NEGRO
    c = ws.cell(R + k, 2, f)
    c.font, c.number_format, c.border = NEG_B, fmt, BORDE
ws.freeze_panes = f"A{H+1}"

# gráfico burndown
ch = LineChart()
ch.title = "Burndown Chart - SC Sprint 5"
ch.y_axis.title = "Story points restantes"
ch.x_axis.title = "Día del sprint"
data = Reference(ws, min_col=6, max_col=7, min_row=H, max_row=ultb)
ch.add_data(data, titles_from_data=True)
ch.set_categories(Reference(ws, min_col=1, min_row=H + 1, max_row=ultb))
real, ide = ch.series
real.graphicalProperties.line.solidFill = "2A78D6"
real.graphicalProperties.line.width = 28000
real.marker.symbol = "circle"
real.marker.size = 7
real.marker.graphicalProperties = GraphicalProperties(solidFill="2A78D6")
real.marker.graphicalProperties.line.solidFill = "2A78D6"
real.smooth = False
ide.graphicalProperties.line.solidFill = "8A8984"
ide.graphicalProperties.line.dashStyle = "dash"
ide.graphicalProperties.line.width = 19000
ide.marker.symbol = "none"
ide.smooth = False
ch.y_axis.scaling.min = 0
ch.y_axis.majorGridlines = ch.y_axis.majorGridlines
ch.height, ch.width = 9, 15.5
ch.roundedCorners = False
ch.legend.position = "b"
ch.legend.overlay = False
ch.title.overlay = False
ch.x_axis.delete = False
ch.y_axis.delete = False
ws.add_chart(ch, f"A{R + len(resumen) + 3}")

bc = BarChart()
bc.type = "col"
bc.title = "Desviación diaria (real - ideal)"
bc.y_axis.title = "SP"
bc.add_data(Reference(ws, min_col=8, min_row=H, max_row=ultb), titles_from_data=True)
bc.set_categories(Reference(ws, min_col=1, min_row=H + 1, max_row=ultb))
bc.series[0].graphicalProperties.solidFill = "E34948"
bc.series[0].graphicalProperties.line.solidFill = "E34948"
bc.height, bc.width = 7, 14
bc.legend = None
bc.roundedCorners = False
bc.title.overlay = False
bc.x_axis.delete = False
bc.y_axis.delete = False
ws.add_chart(bc, f"G{R + len(resumen) + 3}")

# ------------------------------------------------------------------ Sprint 4 real
ws4 = wb.create_sheet("Sprint 4 (Jira real)")
cab = ["Clave", "Historia", "Resumen", "Responsable", "Estado en Jira", "SP", "Épica", "Padre dividido", "Cuenta en alcance"]
cabecera(ws4, 1, cab, [9, 9, 58, 30, 13, 7, 8, 12, 12])
s4 = leer("sprint4_jira_real.csv")
for i, r in enumerate(s4, 2):
    vals = [r["clave"], r["historia"], r["resumen"], r["responsable"], r["estado_jira"], int(r["story_points"]),
            r["epica"], r["es_padre_dividida"], r["cuenta_en_alcance"]]
    for j, v in enumerate(vals, 1):
        c = ws4.cell(i, j, v)
        c.font, c.border = AZUL_IN, BORDE
        if j >= 5:
            c.alignment = CENTRO
u4 = 1 + len(s4)
T = u4 + 2
ws4.cell(T, 3, "Indicadores del Sprint 4 (16-nov-2026)").font = NEG_B
ind = [
    ("Issues en el sprint", f"=COUNTA(A2:A{u4})", "0"),
    ("SP tal como suma Jira (incluye padres divididos)", f"=SUM(F2:F{u4})", "0"),
    ("SP duplicados (historias padre ya divididas)", f'=SUMIFS(F2:F{u4},H2:H{u4},"si")', "0"),
    ("Alcance real sin duplicados (SP)", f'=SUMIFS(F2:F{u4},I2:I{u4},"si")', "0"),
    ("SP terminados (estado Listo)", f'=SUMIFS(F2:F{u4},E2:E{u4},"Listo",I2:I{u4},"si")', "0"),
    ("SP restantes", f"=F{T+4}-F{T+5}", "0"),
    ("Velocidad / compromiso", f"=F{T+5}/F{T+4}", "0.0%"),
]
for k, (lab, f, fmt) in enumerate(ind, 1):
    ws4.cell(T + k, 3, lab).font = NEGRO
    c = ws4.cell(T + k, 6, f)
    c.font, c.number_format, c.alignment = NEG_B, fmt, CENTRO
ws4.cell(T + len(ind) + 2, 3, "Fuente: Jira Software Cloud, proyecto SC, tablero 136, sprint 283 (SC Sprint 4), consulta del 16-nov-2026.").font = Font(name=F, italic=True, color="52514E")
ws4.freeze_panes = "A2"

wb.active = 2
wb.save(OUT)
print("OK", OUT)
