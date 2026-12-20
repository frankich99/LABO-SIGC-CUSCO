"""Generador del libro Excel profesional para Laboratorio 11: Burndown Chart (SIGC-CUSCO).

Lee exclusivamente los datos centralizados desde `datos_lab11.py` y construye
`F:\\unsaac\\Ing de Software\\labo 11\\excel\\Burndown_SIGC_CUSCO_Sprint6.xlsx`
con 5 hojas, formulas vivas OOXML en ingles con valores cacheados exactos,
formato condicional, 4 graficos nativos de Excel y configuracion de impresion limpia.
"""

from __future__ import annotations

from datetime import date, datetime
from pathlib import Path
import sys

import xlsxwriter

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from datos_lab11 import (  # noqa: E402
    BACKLOG_SPRINT6,
    CAMBIOS_ALCANCE_SPRINT6,
    EJEMPLO_GUIA_DATOS,
    EJEMPLO_GUIA_PROYECCION,
    HISTORICO_SPRINTS,
    META,
    METRICAS_CALIDAD_SIGC,
    SPRINT5_REAL_MAIN_HISTORIAS,
    SPRINT6_DIA_CORTE,
    SPRINT6_DURACION,
    SPRINT6_INICIO,
    SPRINT6_UMBRAL_PCT,
    calcular_tabla_burndown_sprint6,
    validar,
)

# Paleta institucional sobria MDSJ / UNSAAC
COLOR_PRIMARY = "#1B4F72"      # Azul institucional oscuro
COLOR_SECONDARY = "#3484A5"    # Azul acento
COLOR_ICE = "#EBF5FB"          # Azul hielo suave (totales / bloques KPI)
COLOR_ZEBRA = "#F7FBFE"        # Fila alterna muy sutil
COLOR_BORDER = "#D5D8DC"       # Borde gris sobrio
COLOR_INPUT_TEXT = "#0000FF"   # Azul semantico: entradas manuales
COLOR_FORMULA_TEXT = "#000000" # Negro semantico: formulas locales
COLOR_LINK_TEXT = "#008000"    # Verde semantico: vinculos entre hojas
COLOR_EDIT_BG = "#FFFDEB"      # Amarillo suave: celdas editables en Daily
COLOR_WARN_BG = "#FEF5E7"      # Ambar suave: nota auditoria DoD
COLOR_WARN_TEXT = "#9A7D0A"

# Semaforos condicionales
SEM_CRIT_BG, SEM_CRIT_FG = "#FADBD8", "#922B21"
SEM_ATRA_BG, SEM_ATRA_FG = "#FCF3CF", "#9A7D0A"
SEM_ADEL_BG, SEM_ADEL_FG = "#D6EAF8", "#1B4F72"
SEM_RITM_BG, SEM_RITM_FG = "#D5F5E3", "#1E8449"


def excel_serial(d: date) -> int:
    """Convierte datetime.date a numero serial de fecha de Excel (sistema 1900)."""
    return (d - date(1899, 12, 30)).days


def build_formats(wb: xlsxwriter.Workbook) -> dict:
    """Construye el catalogo completo de formatos Calibri 11pt."""
    base = {"font_name": "Calibri", "font_size": 11, "valign": "vcenter"}

    def f(**kwargs):
        cfg = dict(base)
        cfg.update(kwargs)
        return wb.add_format(cfg)

    return {
        "banner": f(
            font_size=15,
            bold=True,
            font_color="#FFFFFF",
            bg_color=COLOR_PRIMARY,
            align="left",
            indent=1,
        ),
        "subtitle": f(
            font_size=10.5,
            italic=True,
            font_color=COLOR_PRIMARY,
            bg_color=COLOR_ICE,
            align="left",
            indent=1,
            bottom=2,
            bottom_color=COLOR_PRIMARY,
        ),
        "sec_hdr": f(
            font_size=11.5,
            bold=True,
            font_color="#FFFFFF",
            bg_color=COLOR_SECONDARY,
            align="left",
            indent=1,
        ),
        "tbl_hdr": f(
            font_size=10.5,
            bold=True,
            font_color="#FFFFFF",
            bg_color=COLOR_PRIMARY,
            align="center",
            text_wrap=True,
            border=1,
            border_color=COLOR_PRIMARY,
        ),
        "tbl_hdr_left": f(
            font_size=10.5,
            bold=True,
            font_color="#FFFFFF",
            bg_color=COLOR_PRIMARY,
            align="left",
            text_wrap=True,
            border=1,
            border_color=COLOR_PRIMARY,
        ),
        "lbl": f(
            bold=True,
            font_color=COLOR_PRIMARY,
            bg_color=COLOR_ZEBRA,
            align="left",
            border=1,
            border_color=COLOR_BORDER,
            text_wrap=True,
        ),
        "lbl_plain": f(
            font_color="#1C2833",
            bg_color="#FFFFFF",
            align="left",
            border=1,
            border_color=COLOR_BORDER,
            text_wrap=True,
        ),
        "text": f(
            font_color="#1C2833",
            align="left",
            border=1,
            border_color=COLOR_BORDER,
            text_wrap=True,
        ),
        "text_zebra": f(
            font_color="#1C2833",
            bg_color=COLOR_ZEBRA,
            align="left",
            border=1,
            border_color=COLOR_BORDER,
            text_wrap=True,
        ),
        "text_center": f(
            font_color="#1C2833",
            align="center",
            border=1,
            border_color=COLOR_BORDER,
            text_wrap=True,
        ),
        "text_center_zebra": f(
            font_color="#1C2833",
            bg_color=COLOR_ZEBRA,
            align="center",
            border=1,
            border_color=COLOR_BORDER,
            text_wrap=True,
        ),
        "text_edit": f(
            font_color=COLOR_INPUT_TEXT,
            bg_color=COLOR_EDIT_BG,
            align="left",
            border=1,
            border_color=COLOR_BORDER,
            text_wrap=True,
        ),
        "input_int": f(
            font_color=COLOR_INPUT_TEXT,
            align="center",
            num_format="#,##0",
            border=1,
            border_color=COLOR_BORDER,
        ),
        "input_int_edit": f(
            font_color=COLOR_INPUT_TEXT,
            bg_color=COLOR_EDIT_BG,
            align="center",
            num_format="#,##0",
            border=1,
            border_color=COLOR_BORDER,
        ),
        "input_pct": f(
            font_color=COLOR_INPUT_TEXT,
            align="center",
            num_format="0.0%",
            border=1,
            border_color=COLOR_BORDER,
        ),
        "input_date": f(
            font_color=COLOR_INPUT_TEXT,
            align="center",
            num_format="dd/mm/yyyy",
            border=1,
            border_color=COLOR_BORDER,
        ),
        "formula_int": f(
            font_color=COLOR_FORMULA_TEXT,
            align="center",
            num_format="#,##0",
            border=1,
            border_color=COLOR_BORDER,
        ),
        "formula_int_zebra": f(
            font_color=COLOR_FORMULA_TEXT,
            bg_color=COLOR_ZEBRA,
            align="center",
            num_format="#,##0",
            border=1,
            border_color=COLOR_BORDER,
        ),
        "formula_dec1": f(
            font_color=COLOR_FORMULA_TEXT,
            align="center",
            num_format="0.0",
            border=1,
            border_color=COLOR_BORDER,
        ),
        "formula_dec1_zebra": f(
            font_color=COLOR_FORMULA_TEXT,
            bg_color=COLOR_ZEBRA,
            align="center",
            num_format="0.0",
            border=1,
            border_color=COLOR_BORDER,
        ),
        "formula_dec2": f(
            font_color=COLOR_FORMULA_TEXT,
            align="center",
            num_format="0.00",
            border=1,
            border_color=COLOR_BORDER,
        ),
        "formula_signed1": f(
            font_color=COLOR_FORMULA_TEXT,
            align="center",
            num_format="+0.0;-0.0;0.0",
            border=1,
            border_color=COLOR_BORDER,
        ),
        "formula_signed1_zebra": f(
            font_color=COLOR_FORMULA_TEXT,
            bg_color=COLOR_ZEBRA,
            align="center",
            num_format="+0.0;-0.0;0.0",
            border=1,
            border_color=COLOR_BORDER,
        ),
        "formula_signed2": f(
            font_color=COLOR_FORMULA_TEXT,
            align="center",
            num_format="+0.00;-0.00;0.00",
            border=1,
            border_color=COLOR_BORDER,
        ),
        "formula_pct": f(
            font_color=COLOR_FORMULA_TEXT,
            align="center",
            num_format="0.0%",
            border=1,
            border_color=COLOR_BORDER,
        ),
        "formula_pct_zebra": f(
            font_color=COLOR_FORMULA_TEXT,
            bg_color=COLOR_ZEBRA,
            align="center",
            num_format="0.0%",
            border=1,
            border_color=COLOR_BORDER,
        ),
        "formula_date": f(
            font_color=COLOR_FORMULA_TEXT,
            align="center",
            num_format="dd/mm/yyyy",
            border=1,
            border_color=COLOR_BORDER,
        ),
        "formula_date_zebra": f(
            font_color=COLOR_FORMULA_TEXT,
            bg_color=COLOR_ZEBRA,
            align="center",
            num_format="dd/mm/yyyy",
            border=1,
            border_color=COLOR_BORDER,
        ),
        "formula_txt_center": f(
            font_color=COLOR_FORMULA_TEXT,
            align="center",
            border=1,
            border_color=COLOR_BORDER,
        ),
        "link_int": f(
            font_color=COLOR_LINK_TEXT,
            bold=True,
            align="center",
            num_format="#,##0",
            border=1,
            border_color=COLOR_BORDER,
        ),
        "link_txt_center": f(
            font_color=COLOR_LINK_TEXT,
            align="center",
            border=1,
            border_color=COLOR_BORDER,
        ),
        "total_lbl": f(
            bold=True,
            font_color=COLOR_PRIMARY,
            bg_color=COLOR_ICE,
            align="left",
            text_wrap=True,
            border=1,
            border_color=COLOR_BORDER,
            top=2,
            top_color=COLOR_PRIMARY,
            bottom=2,
            bottom_color=COLOR_PRIMARY,
        ),
        "total_center": f(
            bold=True,
            font_color=COLOR_PRIMARY,
            bg_color=COLOR_ICE,
            align="center",
            text_wrap=True,
            border=1,
            border_color=COLOR_BORDER,
            top=2,
            top_color=COLOR_PRIMARY,
            bottom=2,
            bottom_color=COLOR_PRIMARY,
        ),
        "total_int": f(
            bold=True,
            font_color=COLOR_FORMULA_TEXT,
            bg_color=COLOR_ICE,
            align="center",
            num_format="#,##0",
            border=1,
            border_color=COLOR_BORDER,
            top=2,
            top_color=COLOR_PRIMARY,
            bottom=2,
            bottom_color=COLOR_PRIMARY,
        ),
        "total_signed_int": f(
            bold=True,
            font_color=COLOR_FORMULA_TEXT,
            bg_color=COLOR_ICE,
            align="center",
            num_format="+#,##0;-#,##0;0",
            border=1,
            border_color=COLOR_BORDER,
            top=2,
            top_color=COLOR_PRIMARY,
            bottom=2,
            bottom_color=COLOR_PRIMARY,
        ),
        "total_dec1": f(
            bold=True,
            font_color=COLOR_FORMULA_TEXT,
            bg_color=COLOR_ICE,
            align="center",
            num_format="0.0",
            border=1,
            border_color=COLOR_BORDER,
            top=2,
            top_color=COLOR_PRIMARY,
            bottom=2,
            bottom_color=COLOR_PRIMARY,
        ),
        "total_signed2": f(
            bold=True,
            font_color=COLOR_FORMULA_TEXT,
            bg_color=COLOR_ICE,
            align="center",
            num_format="+0.00;-0.00;0.00",
            border=1,
            border_color=COLOR_BORDER,
            top=2,
            top_color=COLOR_PRIMARY,
            bottom=2,
            bottom_color=COLOR_PRIMARY,
        ),
        "total_pct": f(
            bold=True,
            font_color=COLOR_FORMULA_TEXT,
            bg_color=COLOR_ICE,
            align="center",
            num_format="0.0%",
            border=1,
            border_color=COLOR_BORDER,
            top=2,
            top_color=COLOR_PRIMARY,
            bottom=2,
            bottom_color=COLOR_PRIMARY,
        ),
        "total_hist_cnt": f(
            bold=True,
            font_color=COLOR_FORMULA_TEXT,
            bg_color=COLOR_ICE,
            align="center",
            num_format='0" historias"',
            border=1,
            border_color=COLOR_BORDER,
            top=2,
            top_color=COLOR_PRIMARY,
            bottom=2,
            bottom_color=COLOR_PRIMARY,
        ),
        "total_reales_cnt": f(
            bold=True,
            font_color=COLOR_FORMULA_TEXT,
            bg_color=COLOR_ICE,
            align="center",
            num_format='0" reales"',
            border=1,
            border_color=COLOR_BORDER,
            top=2,
            top_color=COLOR_PRIMARY,
            bottom=2,
            bottom_color=COLOR_PRIMARY,
        ),
        "total_proy_cnt": f(
            bold=True,
            font_color=COLOR_FORMULA_TEXT,
            bg_color=COLOR_ICE,
            align="center",
            num_format='0" proy."',
            border=1,
            border_color=COLOR_BORDER,
            top=2,
            top_color=COLOR_PRIMARY,
            bottom=2,
            bottom_color=COLOR_PRIMARY,
        ),
        "kpi_hdr": f(
            font_size=10.5,
            bold=True,
            font_color="#FFFFFF",
            bg_color=COLOR_SECONDARY,
            align="left",
            indent=1,
            border=1,
            border_color=COLOR_SECONDARY,
        ),
        "kpi_lbl": f(
            font_size=10,
            bold=True,
            font_color="#1C2833",
            bg_color=COLOR_ZEBRA,
            align="left",
            border=1,
            border_color=COLOR_BORDER,
        ),
        "kpi_val_int": f(
            font_size=10.5,
            bold=True,
            font_color=COLOR_FORMULA_TEXT,
            bg_color="#FFFFFF",
            align="center",
            num_format="#,##0",
            border=1,
            border_color=COLOR_BORDER,
        ),
        "kpi_val_signed1": f(
            font_size=10.5,
            bold=True,
            font_color=COLOR_FORMULA_TEXT,
            bg_color="#FFFFFF",
            align="center",
            num_format="+0.0;-0.0;0.0",
            border=1,
            border_color=COLOR_BORDER,
        ),
        "kpi_val_dec2": f(
            font_size=10.5,
            bold=True,
            font_color=COLOR_FORMULA_TEXT,
            bg_color="#FFFFFF",
            align="center",
            num_format="0.00",
            border=1,
            border_color=COLOR_BORDER,
        ),
        "kpi_val_signed2": f(
            font_size=10.5,
            bold=True,
            font_color=COLOR_FORMULA_TEXT,
            bg_color="#FFFFFF",
            align="center",
            num_format="+0.00;-0.00;0.00",
            border=1,
            border_color=COLOR_BORDER,
        ),
        "kpi_note": f(
            font_size=9.5,
            font_color="#2C3E50",
            bg_color="#FFFFFF",
            align="left",
            border=1,
            border_color=COLOR_BORDER,
            text_wrap=True,
        ),
        "dod_lbl": f(
            font_size=10,
            bold=True,
            font_color=COLOR_WARN_TEXT,
            bg_color=COLOR_WARN_BG,
            align="left",
            border=1,
            border_color="#E5C07B",
        ),
        "dod_val": f(
            font_size=10,
            bold=True,
            font_color=COLOR_WARN_TEXT,
            bg_color=COLOR_WARN_BG,
            align="center",
            num_format='0" SP pend. PR"',
            border=1,
            border_color="#E5C07B",
        ),
        "dod_note": f(
            font_size=9.5,
            bold=True,
            font_color=COLOR_WARN_TEXT,
            bg_color=COLOR_WARN_BG,
            align="left",
            border=1,
            border_color="#E5C07B",
            text_wrap=True,
        ),
        "corte_int": f(
            bold=True,
            font_color=COLOR_FORMULA_TEXT,
            bg_color=COLOR_ICE,
            align="center",
            num_format="#,##0",
            border=1,
            border_color=COLOR_BORDER,
            bottom=2,
            bottom_color=COLOR_PRIMARY,
        ),
        "corte_edit_int": f(
            bold=True,
            font_color=COLOR_INPUT_TEXT,
            bg_color=COLOR_EDIT_BG,
            align="center",
            num_format="#,##0",
            border=1,
            border_color=COLOR_BORDER,
            bottom=2,
            bottom_color=COLOR_PRIMARY,
        ),
        "corte_date": f(
            bold=True,
            font_color=COLOR_FORMULA_TEXT,
            bg_color=COLOR_ICE,
            align="center",
            num_format="dd/mm/yyyy",
            border=1,
            border_color=COLOR_BORDER,
            bottom=2,
            bottom_color=COLOR_PRIMARY,
        ),
        "corte_dec1": f(
            bold=True,
            font_color=COLOR_FORMULA_TEXT,
            bg_color=COLOR_ICE,
            align="center",
            num_format="0.0",
            border=1,
            border_color=COLOR_BORDER,
            bottom=2,
            bottom_color=COLOR_PRIMARY,
        ),
        "corte_signed1": f(
            bold=True,
            font_color=COLOR_FORMULA_TEXT,
            bg_color=COLOR_ICE,
            align="center",
            num_format="+0.0;-0.0;0.0",
            border=1,
            border_color=COLOR_BORDER,
            bottom=2,
            bottom_color=COLOR_PRIMARY,
        ),
        "corte_txt_center": f(
            bold=True,
            font_color=COLOR_PRIMARY,
            bg_color=COLOR_ICE,
            align="center",
            border=1,
            border_color=COLOR_BORDER,
            bottom=2,
            bottom_color=COLOR_PRIMARY,
        ),
        "corte_txt_edit": f(
            bold=True,
            font_color=COLOR_INPUT_TEXT,
            bg_color=COLOR_EDIT_BG,
            align="left",
            border=1,
            border_color=COLOR_BORDER,
            bottom=2,
            bottom_color=COLOR_PRIMARY,
            text_wrap=True,
        ),
        "sem_crit": f(bold=True, font_color=SEM_CRIT_FG, bg_color=SEM_CRIT_BG, align="center"),
        "sem_atra": f(bold=True, font_color=SEM_ATRA_FG, bg_color=SEM_ATRA_BG, align="center"),
        "sem_adel": f(bold=True, font_color=SEM_ADEL_FG, bg_color=SEM_ADEL_BG, align="center"),
        "sem_ritm": f(bold=True, font_color=SEM_RITM_FG, bg_color=SEM_RITM_BG, align="center"),
        "note_box": f(
            font_color="#1C2833",
            bg_color="#F8FBFD",
            align="left",
            valign="top",
            border=1,
            border_color=COLOR_SECONDARY,
            text_wrap=True,
        ),
        "warn_box": f(
            font_color=COLOR_WARN_TEXT,
            bg_color=COLOR_WARN_BG,
            align="left",
            valign="top",
            border=1,
            border_color="#D4AC0D",
            text_wrap=True,
        ),
        "step_num": f(
            font_size=12,
            bold=True,
            font_color="#FFFFFF",
            bg_color=COLOR_PRIMARY,
            align="center",
            border=1,
            border_color=COLOR_PRIMARY,
        ),
        "swatch_blue_edit": f(
            bold=True,
            font_color=COLOR_INPUT_TEXT,
            bg_color=COLOR_EDIT_BG,
            align="center",
            border=1,
            border_color=COLOR_BORDER,
        ),
        "swatch_blue": f(
            bold=True,
            font_color=COLOR_INPUT_TEXT,
            bg_color="#FFFFFF",
            align="center",
            border=1,
            border_color=COLOR_BORDER,
        ),
        "swatch_formula": f(
            bold=True,
            font_color=COLOR_FORMULA_TEXT,
            bg_color="#FFFFFF",
            align="center",
            border=1,
            border_color=COLOR_BORDER,
        ),
        "swatch_link": f(
            bold=True,
            font_color=COLOR_LINK_TEXT,
            bg_color="#FFFFFF",
            align="center",
            border=1,
            border_color=COLOR_BORDER,
        ),
    }


def configure_page(ws, landscape: bool = True, fit_w: int = 1, fit_h: int = 1) -> None:
    """Configura presentacion limpia sin cuadricula y ajuste de impresion."""
    ws.hide_gridlines(2)
    if landscape:
        ws.set_landscape()
    else:
        ws.set_portrait()
    ws.set_paper(9)  # A4
    ws.set_margins(left=0.35, right=0.35, top=0.35, bottom=0.35)
    ws.fit_to_pages(fit_w, fit_h)
    ws.center_horizontally()


# ---------------------------------------------------------------------------
# HOJA 1: Instrucciones
# ---------------------------------------------------------------------------
def build_hoja_instrucciones(wb: xlsxwriter.Workbook, fmts: dict) -> None:
    ws = wb.add_worksheet("Instrucciones")
    configure_page(ws, landscape=True, fit_w=1, fit_h=1)

    widths = [18, 28, 22, 22, 22, 34]
    for col, w in enumerate(widths):
        ws.set_column(col, col, w)

    ws.set_row(0, 32)
    ws.merge_range("A1:F1", "LABORATORIO 11: BURNDOWN CHART — SIGC-CUSCO (MDSJ)", fmts["banner"])
    ws.set_row(1, 20)
    ws.merge_range(
        "A2:F2",
        f"{META['curso']} ({META['semestre']}) | {META['entidad']} | Fecha de corte verificado: {META['fecha_corte']}",
        fmts["subtitle"],
    )

    # Ficha tecnica del proyecto
    ws.set_row(3, 22)
    ws.merge_range("A4:F4", "1. FICHA DEL ENTREGABLE Y CONTEXTO DE VERIFICACIÓN", fmts["sec_hdr"])

    integrantes_txt = " | ".join(f"{n} ({c} - {r})" for n, c, r in META["integrantes"])
    ficha = [
        ("Proyecto / Entidad", f"{META['proyecto_nombre']} — {META['entidad']}"),
        ("Sprint analizado", "SC Sprint 6 (30/11/2026 – 11/12/2026, 10 días hábiles) | Corte real: Lunes 07/12/2026 (Día 6)"),
        ("Integrantes", integrantes_txt),
        ("Docentes / Contraparte", f"Teoría: {META['docente_teoria']} | Prácticas: {META['docente_practicas']} | OTI-MDSJ: {META['contraparte']}"),
        ("Fuentes auditadas", f"Jira {META['jira_url']} (Proyecto {META['jira_proyecto']}, Board {META['jira_board_scrum']}/{META['jira_board_kanban']}) | Git {META['repo_url']}"),
        (
            "Calidad técnica al 07/12",
            f"{METRICAS_CALIDAD_SIGC['pest_casos']} pruebas Pest ({METRICAS_CALIDAD_SIGC['pest_aserciones']} aserciones) + "
            f"{METRICAS_CALIDAD_SIGC['vitest_casos']} Vitest = {METRICAS_CALIDAD_SIGC['tests_totales']} tests | "
            f"PHPStan Nivel {METRICAS_CALIDAD_SIGC['phpstan_nivel']} OK | "
            f"{METRICAS_CALIDAD_SIGC['errores_5xx_puerto8000']} errores 5xx en puerto 8000.",
        ),
    ]
    for idx, (k, v) in enumerate(ficha, start=4):
        ws.set_row(idx, 22)
        ws.write(idx, 0, k, fmts["lbl"])
        ws.merge_range(idx, 1, idx, 5, v, fmts["text"] if idx % 2 == 0 else fmts["text_zebra"])

    # Leyenda visual de colores
    ws.set_row(11, 22)
    ws.merge_range("A12:F12", "2. LEYENDA VISUAL Y CONVENCIÓN SEMÁNTICA DE CELDAS", fmts["sec_hdr"])
    ws.set_row(12, 20)
    ws.write("A13", "Muestra visual", fmts["tbl_hdr"])
    ws.write("B13", "Tipo de celda", fmts["tbl_hdr"])
    ws.merge_range("C13:F13", "Regla de uso en el libro Excel", fmts["tbl_hdr_left"])

    leyenda = [
        ("Editable Daily", fmts["swatch_blue_edit"], "Entrada manual diaria (Daily Scrum)", "Texto azul (#0000FF) sobre amarillo suave (#FFFDEB). Editar en Daily: Día cierre, Cambio de alcance, Día de corte y Notas."),
        ("Dato manual", fmts["swatch_blue"], "Parámetro o dato base manual", "Texto azul (#0000FF) sobre blanco. Configurar al iniciar el Sprint (Fecha inicio, Duración, Umbral %, SP planificados)."),
        ("=Fórmula()", fmts["swatch_formula"], "Fórmula dinámica local", "Texto negro (#000000). NO sobreescribir; se recalcula automáticamente con Excel."),
        ("='Otra'!A1", fmts["swatch_link"], "Vínculo entre hojas", "Texto verde (#008000). Conecta Backlog Sprint 6, Burndown Sprint 6 e Histórico Sprints sin duplicar datos."),
        ("En ritmo / Adel.", fmts["sem_ritm"], "Semáforo saludable (En ritmo / Adelantado)", "Desviación <= 0 SP (En ritmo: [-2, 0]; Adelantado: < -2 SP en azul suave #D6EAF8)."),
        ("Atrasado / Crítico", fmts["sem_crit"], "Semáforo de alerta (Atrasado / Crítico)", "Atrasado (ámbar): Desviación > 0 y <= 5.4 SP. Crítico (rojo): Desviación > umbral 20% (> 5.4 SP)."),
    ]
    for idx, (sample, sample_fmt, tipo, desc) in enumerate(leyenda, start=13):
        ws.set_row(idx, 22)
        ws.write_string(idx, 0, sample, sample_fmt)
        ws.write_string(idx, 1, tipo, fmts["lbl_plain"])
        ws.merge_range(idx, 2, idx, 5, desc, fmts["text"] if idx % 2 == 1 else fmts["text_zebra"])

    # Protocolo de actualizacion diaria en 4 pasos
    ws.set_row(20, 22)
    ws.merge_range("A21:F21", "3. PROTOCOLO DE ACTUALIZACIÓN DIARIA (DAILY SCRUM — 4 PASOS)", fmts["sec_hdr"])
    pasos = [
        ("Paso 1", "Cerrar historias en 'Backlog Sprint 6'", "Cuando una historia cumpla DoD (pruebas Pest/Vitest en verde y PR revisado), ingresar su número de día hábil (1..10) en la columna G ('Día cierre')."),
        ("Paso 2", "Registrar cambios de alcance en 'Burndown Sprint 6'", "Si el Product Owner aprueba trabajo nuevo o retira historias durante el Sprint, anotar el delta en Story Points en la columna C ('Cambio de alcance') del día correspondiente."),
        ("Paso 3", "Actualizar día de corte y bitácora diaria", "Actualizar la celda B5 ('Día de corte actual') y redactar el evento en la columna K ('Evento / Daily Scrum'). Alternativamente ejecutar: python scripts/actualizar_burndown.py."),
        ("Paso 4", "Evaluar semáforo y activar mitigación", "Revisar la desviación (Real - Ideal) y los dos gráficos nativos. Si el semáforo cambia a 'Atrasado' o supera el umbral 'Crítico' (20% = 5.4 SP), destrabar impedimentos o renegociar alcance."),
    ]
    for idx, (paso, titulo, detalle) in enumerate(pasos, start=21):
        ws.set_row(idx, 28)
        ws.write(idx, 0, paso, fmts["step_num"])
        ws.write(idx, 1, titulo, fmts["lbl"])
        ws.merge_range(idx, 2, idx, 5, detalle, fmts["text"] if idx % 2 == 1 else fmts["text_zebra"])

    # Transparencia metodologica y Auditoria DoD
    ws.set_row(26, 22)
    ws.merge_range("A27:F27", "4. TRANSPARENCIA DE DATOS (REALES vs. PROYECCIÓN) Y AUDITORÍA DoD (ramaFRANKI vs. main)", fmts["sec_hdr"])

    ws.set_row(27, 56)
    ws.merge_range(
        "A28:C28",
        "DATOS REALES VERIFICADOS (Días 0–6: 30/11/2026 – 07/12/2026)\n"
        "• Fuente verificable: commits 3e996df y c1d7c2a en ramaFRANKI, 221 Pest + 71 Vitest y verificación en vivo (puerto 8000, 0 errores 5xx).\n"
        "• Avance real: 22 SP cerrados (6/8 historias: SC-26, SC-18, SC-13, SC-34, SC-23, SC-35) y +5 SP de cambio de alcance (SC-16 el Día 3).\n"
        "PROYECCIÓN DE CIERRE (Días 7–10: 08/12/2026 – 11/12/2026): rotulada explícitamente como 'Proyectado' (SC-44 Día 8, SC-16 Día 9 -> 0 SP Día 10).",
        fmts["note_box"],
    )
    ws.merge_range(
        "D28:F28",
        "NOTA CRÍTICA DE AUDITORÍA DoD (ramaFRANKI vs. main)\n"
        "• Aunque 22 SP están técnicamente terminados y probados en 'ramaFRANKI', al 07/12/2026 existen 0 SP integrados en 'main' (32 SP pendientes de PR).\n"
        "• Además permanecen 27 archivos WIP sin commit (SC-44 y SC-16) y 2 hallazgos menores previos al merge: fallback LSP en PeruDevsDniService y fix de instructor_id en CourseForm.vue.\n"
        "• Este libro reporta ambas vistas (técnica verificada y estricta DoD en main) con total transparencia.",
        fmts["warn_box"],
    )

    # Indice de hojas
    ws.set_row(29, 22)
    ws.merge_range("A30:F30", "5. MAPA DE HOJAS DEL LIBRO", fmts["sec_hdr"])
    ws.set_row(30, 20)
    ws.write("A31", "Hoja", fmts["tbl_hdr"])
    ws.merge_range("B31:C31", "Propósito principal", fmts["tbl_hdr_left"])
    ws.merge_range("D31:F31", "Contenido clave y fórmulas", fmts["tbl_hdr_left"])

    hojas = [
        ("Instrucciones", "Guía operativa y transparencia metodológica", "Ficha MDSJ/UNSAAC, leyenda de colores, protocolo Daily en 4 pasos y nota DoD."),
        ("Ejemplo Guia", "Ejercicio base literal de la Guía 11", "Tabla Días 1–3 (30, 25, 20 SP), proyección lineal 5 SP/día hasta Día 7 y gráfico de líneas."),
        ("Backlog Sprint 6", "Registro de historias y carga del equipo", "8 historias (SC-26..SC-16), totales SUM/SUMIFS, cumplimiento y carga por responsable."),
        ("Burndown Sprint 6", "Panel principal de seguimiento diario", "Parámetros, serie Días 0–10 con WORKDAY/SUMIFS/IF, KPIs, semáforos y 2 gráficos nativos."),
        ("Historico Sprints", "Evolución multi-sprint (Sprints 4, 5 y 6)", "Comparativa V/C y V/AF, desglose real Sprint 5 main (31 SP) y gráfico de columnas."),
    ]
    for idx, (h, prop, cont) in enumerate(hojas, start=31):
        ws.set_row(idx, 20)
        ws.write(idx, 0, h, fmts["lbl"])
        ws.merge_range(idx, 1, idx, 2, prop, fmts["text"] if idx % 2 == 1 else fmts["text_zebra"])
        ws.merge_range(idx, 3, idx, 5, cont, fmts["text"] if idx % 2 == 1 else fmts["text_zebra"])

    ws.print_area("A1:F36")


# ---------------------------------------------------------------------------
# HOJA 2: Ejemplo Guia
# ---------------------------------------------------------------------------
def build_hoja_ejemplo_guia(wb: xlsxwriter.Workbook, fmts: dict) -> None:
    ws = wb.add_worksheet("Ejemplo Guia")
    configure_page(ws, landscape=True, fit_w=1, fit_h=1)

    widths = [14, 22, 22, 18, 22, 16, 26]
    for col, w in enumerate(widths):
        ws.set_column(col, col, w)

    ws.set_row(0, 30)
    ws.merge_range("A1:G1", "EJEMPLO BASE DE LA GUÍA 11 — BURNDOWN CHART LINEAL (5 SP/DÍA)", fmts["banner"])
    ws.set_row(1, 19)
    ws.merge_range(
        "A2:G2",
        "Tabla literal de la Guía 11 (Día 1 = 30 SP, Día 2 = 25 SP, Día 3 = 20 SP) + proyección al ritmo constante de 5 SP/día hasta 0 SP (Día 7)",
        fmts["subtitle"],
    )

    # Tabla 1: Datos literales de la Guia 11 (A4:C9)
    ws.set_row(3, 22)
    ws.merge_range("A4:C4", "1. DATOS LITERALES DE LA GUÍA 11", fmts["sec_hdr"])
    ws.set_row(4, 22)
    ws.write("A5", "Día", fmts["tbl_hdr"])
    ws.write("B5", "Puntos restantes", fmts["tbl_hdr"])
    ws.write("C5", "SP quemados / día", fmts["tbl_hdr"])

    for i, (dia, sp_rest, _) in enumerate(EJEMPLO_GUIA_DATOS):
        r = 5 + i  # Excel rows 6, 7, 8
        ws.set_row(r, 20)
        ws.write_number(r, 0, dia, fmts["input_int"])
        ws.write_number(r, 1, sp_rest, fmts["input_int"])
        if i == 0:
            ws.write_formula(r, 2, f"=B{r+1}-B{r+1}", fmts["formula_int"], 0)
        else:
            prev_sp = EJEMPLO_GUIA_DATOS[i - 1][1]
            ws.write_formula(r, 2, f"=B{r}-B{r+1}", fmts["formula_int"], prev_sp - sp_rest)

    ws.set_row(8, 22)
    ws.write("A9", "Total (D1–D3)", fmts["total_lbl"])
    ws.write("B9", "Burn acumulado", fmts["total_center"])
    ws.write_formula("C9", "=SUM(C6:C8)", fmts["total_int"], 10)

    # Bloque de metricas con formulas (E4:G10)
    ws.merge_range("E4:G4", "2. MÉTRICAS CALCULADAS CON FÓRMULAS", fmts["sec_hdr"])
    ws.write("E5", "Métrica", fmts["tbl_hdr_left"])
    ws.write("F5", "Valor", fmts["tbl_hdr"])
    ws.write("G5", "Interpretación", fmts["tbl_hdr_left"])

    metricas = [
        ("Trabajo inicial (Día 1)", "=B6", 30, fmts["formula_int"], "SP al inicio de la serie de la Guía"),
        ("SP quemados acumulados (D1–D3)", "=SUM(C6:C8)", 10, fmts["formula_int"], "Avance observado en 2 jornadas"),
        ("Ritmo promedio (SP/día)", "=AVERAGE(C7:C8)", 5.0, fmts["formula_dec1"], "Velocidad diaria constante"),
        ("Días restantes estimados", "=B8/F8", 4.0, fmts["formula_dec1"], "Jornadas faltantes desde Día 3 hasta 0 SP"),
        ("Día proyectado de cierre (0 SP)", "=A8+F9", 7, fmts["formula_int"], "Cierre lineal exacto al ritmo observado"),
    ]
    for idx, (lbl, formula, cached, fmt_val, interp) in enumerate(metricas, start=5):
        if idx > 8:
            ws.set_row(idx, 20)
        ws.write(idx, 4, lbl, fmts["lbl"])
        ws.write_formula(idx, 5, formula, fmt_val, cached)
        ws.write(idx, 6, interp, fmts["text"] if idx % 2 == 1 else fmts["text_zebra"])

    # Tabla 2: Proyeccion lineal completa D1..D7 (A12:G21)
    ws.set_row(11, 22)
    ws.merge_range("A12:G12", "3. SERIE COMPLETA: DATOS GUÍA 11 vs. PROYECCIÓN LINEAL (5 SP/DÍA)", fmts["sec_hdr"])
    ws.set_row(12, 24)
    headers_t2 = [
        "Día",
        "Puntos restantes (Guía)",
        "Línea ideal (5 SP/día)",
        "SP quemados (ideal)",
        "Desviación (Guía - Ideal)",
        "Estado",
        "Clasificación",
    ]
    for col, h in enumerate(headers_t2):
        ws.write(12, col, h, fmts["tbl_hdr"])

    for i, (dia, real_val, ideal_val, clasif) in enumerate(EJEMPLO_GUIA_PROYECCION):
        r = 13 + i  # Excel rows 14..20
        er = r + 1
        zebra = i % 2 == 1
        ws.set_row(r, 20)
        ws.write_number(r, 0, dia, fmts["input_int"])
        if real_val is not None:
            ws.write_formula(r, 1, f"=B{6+i}", fmts["formula_int_zebra"] if zebra else fmts["formula_int"], real_val)
        else:
            ws.write_blank(r, 1, None, fmts["text_center_zebra"] if zebra else fmts["text_center"])

        ws.write_formula(
            r,
            2,
            f"=$F$6-($F$8*(A{er}-1))",
            fmts["formula_dec1_zebra"] if zebra else fmts["formula_dec1"],
            float(ideal_val),
        )
        if i == 0:
            ws.write_formula(r, 3, f"=C{er}-C{er}", fmts["formula_int"], 0)
        else:
            ws.write_formula(r, 3, f"=C{er-1}-C{er}", fmts["formula_int_zebra"] if zebra else fmts["formula_int"], 5)

        desv_cached = (real_val - ideal_val) if real_val is not None else ""
        ws.write_formula(
            r,
            4,
            f'=IF(ISNUMBER(B{er}),B{er}-C{er},"")',
            fmts["formula_signed1_zebra"] if zebra else fmts["formula_signed1"],
            desv_cached,
        )
        estado_cached = "En ritmo" if real_val is not None else "Proyectado"
        ws.write_formula(
            r,
            5,
            f'=IF(ISNUMBER(B{er}),IF(E{er}=0,"En ritmo",IF(E{er}>0,"Atrasado","Adelantado")),"Proyectado")',
            fmts["formula_txt_center"],
            estado_cached,
        )
        ws.write(r, 6, clasif, fmts["text_center_zebra"] if zebra else fmts["text_center"])

    ws.set_row(20, 22)
    ws.write("A21", "Total", fmts["total_lbl"])
    ws.write("B21", "3 días guía", fmts["total_center"])
    ws.write("C21", "0 SP en Día 7", fmts["total_center"])
    ws.write_formula("D21", "=SUM(D14:D20)", fmts["total_int"], 30)
    ws.write("E21", "0.0 SP", fmts["total_center"])
    ws.write("F21", "Lineal exacto", fmts["total_center"])
    ws.write("G21", "Ritmo constante 5 SP/día", fmts["total_center"])

    # Formato condicional en F14:F20
    ws.conditional_format("F14:F20", {"type": "cell", "criteria": "==", "value": '"En ritmo"', "format": fmts["sem_ritm"]})
    ws.conditional_format("F14:F20", {"type": "cell", "criteria": "==", "value": '"Proyectado"', "format": fmts["sem_adel"]})

    # Grafico nativo de Excel (line): Puntos restantes guia vs Linea ideal 5 SP/dia
    chart = wb.add_chart({"type": "line"})
    chart.show_blanks_as("gap")
    chart.add_series(
        {
            "name": "Puntos restantes (Guía 11)",
            "categories": "='Ejemplo Guia'!$A$14:$A$20",
            "values": "='Ejemplo Guia'!$B$14:$B$20",
            "line": {"color": COLOR_PRIMARY, "width": 2.75},
            "marker": {
                "type": "circle",
                "size": 8,
                "fill": {"color": COLOR_PRIMARY},
                "border": {"color": "#FFFFFF", "width": 1},
            },
            "data_labels": {"value": True, "position": "above", "font": {"name": "Calibri", "size": 9.5, "bold": True, "color": COLOR_PRIMARY}},
        }
    )
    chart.add_series(
        {
            "name": "Línea ideal (5 SP/día)",
            "categories": "='Ejemplo Guia'!$A$14:$A$20",
            "values": "='Ejemplo Guia'!$C$14:$C$20",
            "line": {"color": "#D35400", "width": 2.0, "dash_type": "dash"},
            "marker": {
                "type": "diamond",
                "size": 6,
                "fill": {"color": "#D35400"},
                "border": {"color": "#D35400"},
            },
        }
    )
    chart.set_title({"name": "Ejemplo Base Guía 11 — Puntos Restantes vs. Línea Ideal (5 SP/día)", "name_font": {"name": "Calibri", "size": 12, "bold": True, "color": COLOR_PRIMARY}})
    chart.set_x_axis({"name": "Día", "name_font": {"name": "Calibri", "size": 10, "bold": True}, "num_font": {"name": "Calibri", "size": 9.5}})
    chart.set_y_axis({"name": "Story Points restantes (SP)", "min": 0, "max": 35, "major_unit": 5, "name_font": {"name": "Calibri", "size": 10, "bold": True}, "num_font": {"name": "Calibri", "size": 9.5}, "major_gridlines": {"visible": True, "line": {"color": "#E5E8E8"}}})
    chart.set_legend({"position": "bottom", "font": {"name": "Calibri", "size": 10}})
    chart.set_chartarea({"border": {"color": COLOR_BORDER}})
    chart.set_size({"width": 840, "height": 340})
    ws.insert_chart("A23", chart, {"x_offset": 8, "y_offset": 6})

    ws.print_area("A1:G41")


# ---------------------------------------------------------------------------
# HOJA 3: Backlog Sprint 6
# ---------------------------------------------------------------------------
def build_hoja_backlog(wb: xlsxwriter.Workbook, fmts: dict) -> None:
    ws = wb.add_worksheet("Backlog Sprint 6")
    configure_page(ws, landscape=True, fit_w=1, fit_h=1)

    widths = [11, 11, 46, 26, 15, 13, 13, 16, 22, 48]
    for col, w in enumerate(widths):
        ws.set_column(col, col, w)

    # Fila 1: encabezados exactos (para que filas 2..9 sean las 8 historias y E10 el total = 27)
    ws.set_row(0, 28)
    headers = [
        "Clave",
        "Historia",
        "Resumen",
        "Responsable",
        "SP planificados",
        "SP finales",
        "Día cierre",
        "Estado dinámico",
        "Estado al corte 07/12",
        "Evidencia Git / Tests",
    ]
    for col, h in enumerate(headers):
        ws.write(0, col, h, fmts["tbl_hdr"])

    for idx, h in enumerate(BACKLOG_SPRINT6):
        r = 1 + idx  # Excel rows 2..9
        er = r + 1
        zebra = idx % 2 == 1
        ws.set_row(r, 28)
        ws.write(r, 0, h.clave, fmts["text_center_zebra"] if zebra else fmts["text_center"])
        ws.write(r, 1, h.historia, fmts["text_center_zebra"] if zebra else fmts["text_center"])
        ws.write(r, 2, h.resumen, fmts["text_zebra"] if zebra else fmts["text"])
        ws.write(r, 3, h.responsable, fmts["text_zebra"] if zebra else fmts["text"])
        ws.write_number(r, 4, h.sp_plan, fmts["input_int"])
        ws.write_number(r, 5, h.sp_final, fmts["input_int"])
        if h.dia_cierre is not None:
            ws.write_number(r, 6, h.dia_cierre, fmts["input_int_edit"])
        else:
            ws.write_blank(r, 6, None, fmts["input_int_edit"])

        if h.dia_cierre is None:
            est_cached = "Pendiente"
        elif h.dia_cierre <= SPRINT6_DIA_CORTE:
            est_cached = "Listo (Real)"
        else:
            est_cached = "Proyectado"

        ws.write_formula(
            r,
            7,
            f'=IF(G{er}="","Pendiente",IF(G{er}<=\'Burndown Sprint 6\'!$B$5,"Listo (Real)","Proyectado"))',
            fmts["link_txt_center"],
            est_cached,
        )
        ws.write(r, 8, h.estado_corte, fmts["text_center_zebra"] if zebra else fmts["text_center"])
        ws.write(r, 9, h.evidencia, fmts["text_zebra"] if zebra else fmts["text"])

    # Fila 10: Totales dinamicos (E10 = 27, F10 = 32)
    ws.set_row(9, 24)
    ws.write("A10", "TOTAL", fmts["total_lbl"])
    ws.write_formula("B10", "=COUNTA(A2:A9)", fmts["total_hist_cnt"], len(BACKLOG_SPRINT6))
    ws.write("C10", "Backlog SC Sprint 6 (30/11/2026 – 11/12/2026)", fmts["total_lbl"])
    ws.write("D10", "3 responsables", fmts["total_center"])
    ws.write_formula("E10", "=SUM(E2:E9)", fmts["total_int"], sum(h.sp_plan for h in BACKLOG_SPRINT6))
    ws.write_formula("F10", "=SUM(F2:F9)", fmts["total_int"], sum(h.sp_final for h in BACKLOG_SPRINT6))
    ws.write_formula("G10", '=COUNTIF(H2:H9,"Listo (Real)")', fmts["total_reales_cnt"], 6)
    ws.write_formula("H10", '=COUNTIF(H2:H9,"Proyectado")', fmts["total_proy_cnt"], 2)
    ws.write("I10", "22 SP reales / 10 WIP", fmts["total_center"])
    ws.write_formula("J10", '="Cambio de alcance neto: +"&(F10-E10)&" SP (SC-16)"', fmts["total_lbl"], "Cambio de alcance neto: +5 SP (SC-16)")

    # Formato condicional sobre H2:H9
    ws.conditional_format("H2:H9", {"type": "cell", "criteria": "==", "value": '"Listo (Real)"', "format": fmts["sem_ritm"]})
    ws.conditional_format("H2:H9", {"type": "cell", "criteria": "==", "value": '"Proyectado"', "format": fmts["sem_adel"]})
    ws.conditional_format("H2:H9", {"type": "cell", "criteria": "==", "value": '"Pendiente"', "format": fmts["sem_atra"]})

    # Bloque 1: Resumen dinamico de cumplimiento (A12:F21)
    ws.set_row(11, 22)
    ws.merge_range("A12:F12", "RESUMEN DINÁMICO DE CUMPLIMIENTO (FÓRMULAS SUM / SUMIFS)", fmts["sec_hdr"])
    ws.set_row(12, 22)
    ws.merge_range("A13:D13", "Indicador de avance", fmts["tbl_hdr_left"])
    ws.write("E13", "Valor", fmts["tbl_hdr"])
    ws.write("F13", "Referencia", fmts["tbl_hdr"])

    resumen_rows = [
        ("Compromiso inicial del Sprint (SP planificados)", "=E10", 27, fmts["formula_int"], "SP (7 HU plan.)"),
        ("Alcance final del Sprint (incluye +5 SP SC-16)", "=F10", 32, fmts["formula_int"], "SP (8 HU totales)"),
        ("SP terminados reales al Día de corte (<= Día 6)", '=SUMIFS(F2:F9,G2:G9,"<="&\'Burndown Sprint 6\'!$B$5)', 22, fmts["link_int"], "SP (6/8 HU)"),
        ("SP pendientes / proyectados al corte (> Día 6)", '=SUMIFS(F2:F9,G2:G9,">"&\'Burndown Sprint 6\'!$B$5)', 10, fmts["link_int"], "SP (2/8 HU)"),
        ("SP proyectados al cierre del Sprint (<= Día 10)", '=SUMIFS(F2:F9,G2:G9,"<=10")', 32, fmts["formula_int"], "SP (8/8 HU)"),
        ("Cumplimiento real sobre compromiso inicial (22 / 27)", "=E16/E14", 22 / 27, fmts["formula_pct"], "% sobre plan"),
        ("Cumplimiento real sobre alcance final (22 / 32)", "=E16/E15", 22 / 32, fmts["formula_pct"], "% sobre alcance"),
        ("Cumplimiento proyectado al cierre (32 / 32)", "=E18/E15", 1.0, fmts["formula_pct"], "% al Día 10"),
    ]
    for idx, (lbl, formula, cached, fmt_val, ref_txt) in enumerate(resumen_rows, start=13):
        ws.set_row(idx, 20)
        ws.merge_range(idx, 0, idx, 3, lbl, fmts["lbl"] if idx in (15, 18, 20) else fmts["lbl_plain"])
        ws.write_formula(idx, 4, formula, fmt_val, cached)
        ws.write(idx, 5, ref_txt, fmts["text_center"])

    # Bloque lateral de Nota DoD (H12:J21)
    ws.merge_range("H12:J12", "CONTROL DE CALIDAD Y AUDITORÍA DoD (07/12/2026)", fmts["sec_hdr"])
    ws.merge_range(
        "H13:J21",
        "• Verificación técnica en ramaFRANKI (07/12/2026):\n"
        "  6 historias cerradas (22 SP) respaldadas por commits 3e996df y c1d7c2a, 221 pruebas Pest (1,012 aserciones), 71 pruebas Vitest, PHPStan Nivel 7 sin errores y auditoría en vivo (puerto 8000, 0 errores 5xx).\n\n"
        "• Brecha de integración en rama main (DoD estricta):\n"
        "  0 SP integrados en main al 07/12/2026 -> 32 SP pendientes de PR. Restan SC-44 (5 SP, Día 8) y SC-16 (5 SP, Día 9) en working tree local (27 archivos WIP).",
        fmts["warn_box"],
    )

    # Bloque 2: Tabla resumen de carga por responsable (C23:I28)
    ws.set_row(22, 22)
    ws.merge_range("A23:J23", "CARGA Y AVANCE POR RESPONSABLE (FÓRMULAS COUNTIF / SUMIFS)", fmts["sec_hdr"])
    ws.set_row(23, 22)
    ws.merge_range("A24:B24", "Código", fmts["tbl_hdr"])
    ws.write("C24", "Responsable", fmts["tbl_hdr_left"])
    ws.write("D24", "Rol en SIGC-CUSCO", fmts["tbl_hdr_left"])
    ws.write("E24", "Historias", fmts["tbl_hdr"])
    ws.write("F24", "SP Plan.", fmts["tbl_hdr"])
    ws.write("G24", "SP Finales", fmts["tbl_hdr"])
    ws.write("H24", "SP Reales (D6)", fmts["tbl_hdr"])
    ws.write("I24", "Avance Real (%)", fmts["tbl_hdr"])
    ws.write("J24", "Detalle de historias asignadas", fmts["tbl_hdr_left"])

    responsables = [
        ("133962", "Choquenaira, Noe Franklin", "Líder Técnico / Scrum Master", "SC-26 (3), SC-34 (3), SC-35 (5), SC-16 (+5 proy.)"),
        ("210921", "Ccama, Carolay", "Desarrolladora Fullstack / PDP", "SC-18 (3), SC-13 (5) — 100% cerradas al Día 2"),
        ("103179", "Yaranga, Aldo", "Desarrollador Backend / Offline", "SC-23 (3 cerrada D2), SC-44 (5 WIP proy. D8)"),
    ]
    for idx, (cod, nombre, rol, det) in enumerate(responsables, start=24):
        er = idx + 1  # Excel rows 25, 26, 27
        zebra = idx % 2 == 1
        ws.set_row(idx, 22)
        h_list = [h for h in BACKLOG_SPRINT6 if h.responsable == nombre]
        n_hu = len(h_list)
        sp_p = sum(h.sp_plan for h in h_list)
        sp_f = sum(h.sp_final for h in h_list)
        sp_r = sum(h.sp_final for h in h_list if h.dia_cierre is not None and h.dia_cierre <= SPRINT6_DIA_CORTE)
        av = sp_r / sp_f if sp_f else 0.0

        ws.merge_range(idx, 0, idx, 1, cod, fmts["text_center_zebra"] if zebra else fmts["text_center"])
        ws.write(idx, 2, nombre, fmts["lbl"])
        ws.write(idx, 3, rol, fmts["text_zebra"] if zebra else fmts["text"])
        ws.write_formula(idx, 4, f"=COUNTIF($D$2:$D$9,C{er})", fmts["formula_int_zebra"] if zebra else fmts["formula_int"], n_hu)
        ws.write_formula(idx, 5, f"=SUMIFS($E$2:$E$9,$D$2:$D$9,C{er})", fmts["formula_int_zebra"] if zebra else fmts["formula_int"], sp_p)
        ws.write_formula(idx, 6, f"=SUMIFS($F$2:$F$9,$D$2:$D$9,C{er})", fmts["formula_int_zebra"] if zebra else fmts["formula_int"], sp_f)
        ws.write_formula(
            idx,
            7,
            f'=SUMIFS($F$2:$F$9,$D$2:$D$9,C{er},$G$2:$G$9,"<="&\'Burndown Sprint 6\'!$B$5)',
            fmts["link_int"],
            sp_r,
        )
        ws.write_formula(idx, 8, f"=IF(G{er}=0,0,H{er}/G{er})", fmts["formula_pct_zebra"] if zebra else fmts["formula_pct"], av)
        ws.write(idx, 9, det, fmts["text_zebra"] if zebra else fmts["text"])

    ws.set_row(27, 23)
    ws.merge_range("A28:B28", "TOTAL", fmts["total_center"])
    ws.write("C28", "TOTAL EQUIPO SIGC-CUSCO", fmts["total_lbl"])
    ws.write("D28", "3 integrantes", fmts["total_center"])
    ws.write_formula("E28", "=SUM(E25:E27)", fmts["total_int"], 8)
    ws.write_formula("F28", "=SUM(F25:F27)", fmts["total_int"], 27)
    ws.write_formula("G28", "=SUM(G25:G27)", fmts["total_int"], 32)
    ws.write_formula("H28", "=SUM(H25:H27)", fmts["total_int"], 22)
    ws.write_formula("I28", "=IF(G28=0,0,H28/G28)", fmts["total_pct"], 22 / 32)
    ws.write("J28", "Distribución balanceada (100% trazable con Backlog Sprint 6)", fmts["total_lbl"])

    ws.print_area("A1:J28")


# ---------------------------------------------------------------------------
# HOJA 4: Burndown Sprint 6
# ---------------------------------------------------------------------------
def build_hoja_burndown(wb: xlsxwriter.Workbook, fmts: dict) -> None:
    ws = wb.add_worksheet("Burndown Sprint 6")
    configure_page(ws, landscape=True, fit_w=1, fit_h=1)
    ws.set_margins(left=0.25, right=0.25, top=0.30, bottom=0.30)

    # Anchos holgados para evitar ### y permitir 2 graficos limpios debajo sin solape
    widths = [24, 13, 13, 13, 14, 14, 12, 12, 13, 19, 60]
    for col, w in enumerate(widths):
        ws.set_column(col, col, w)

    filas = calcular_tabla_burndown_sprint6()
    compromiso = sum(h.sp_plan for h in BACKLOG_SPRINT6)  # 27
    umbral_sp = round(compromiso * SPRINT6_UMBRAL_PCT, 2)  # 5.4
    ritmo_ideal = round(compromiso / SPRINT6_DURACION, 2)  # 2.7
    fila_corte = filas[SPRINT6_DIA_CORTE]
    desv_d1_d6 = [filas[d]["desviacion"] for d in range(1, SPRINT6_DIA_CORTE + 1)]
    media_desv_d1_d6 = sum(desv_d1_d6) / len(desv_d1_d6)
    burn_rate_d1_d6 = fila_corte["terminados_acum"] / SPRINT6_DIA_CORTE

    # Banner superior
    ws.set_row(0, 28)
    ws.merge_range("A1:K1", "BURNDOWN CHART — SIGC-CUSCO (SC SPRINT 6: 30/11/2026 – 11/12/2026)", fmts["banner"])
    ws.set_row(1, 18)
    ws.merge_range(
        "A2:K2",
        "Seguimiento diario de Story Points restantes vs. línea ideal | Corte real verificado: Lunes 07/12/2026 (Día 6) | MDSJ — UNSAAC 2026-II",
        fmts["subtitle"],
    )

    # Bloque de parametros exacto en A3:B9 (con nota breve en C3:C9)
    for r in range(2, 8):
        ws.set_row(r, 20)
    ws.set_row(8, 28)  # Fila 9 holgada para nota de Auditoria DoD (main)

    ws.write("A3", "Fecha inicio", fmts["lbl"])
    ws.write_datetime("B3", datetime(SPRINT6_INICIO.year, SPRINT6_INICIO.month, SPRINT6_INICIO.day), fmts["input_date"])
    ws.write("C3", "Lunes inicio", fmts["kpi_note"])

    ws.write("A4", "Duración (días hábiles)", fmts["lbl"])
    ws.write_number("B4", SPRINT6_DURACION, fmts["input_int"])
    ws.write("C4", "Lun–Vie (2 sem)", fmts["kpi_note"])

    ws.write("A5", "Día de corte actual", fmts["lbl"])
    ws.write_number("B5", SPRINT6_DIA_CORTE, fmts["input_int_edit"])
    ws.write("C5", "07/12/2026", fmts["kpi_note"])

    ws.write("A6", "Compromiso inicial (SP)", fmts["lbl"])
    ws.write_formula("B6", "='Backlog Sprint 6'!E10", fmts["link_int"], compromiso)
    ws.write("C6", "Vínculo Backlog", fmts["kpi_note"])

    ws.write("A7", "Umbral de alerta (%)", fmts["lbl"])
    ws.write_number("B7", SPRINT6_UMBRAL_PCT, fmts["input_pct"])
    ws.write("C7", "Regla Scrum", fmts["kpi_note"])

    ws.write("A8", "Umbral de alerta (SP)", fmts["lbl"])
    ws.write_formula("B8", "=B6*B7", fmts["formula_dec1"], umbral_sp)
    ws.write("C8", "Tope 'Crítico'", fmts["kpi_note"])

    ws.write("A9", "Ritmo ideal (SP/día)", fmts["lbl"])
    ws.write_formula("B9", "=B6/B4", fmts["formula_dec1"], ritmo_ideal)
    ws.write("C9", "Pendiente ideal", fmts["kpi_note"])

    # Bloque KPI Resumen Card 1 (D3:G9)
    ws.merge_range("D3:G3", "KPIs DE CONTROL AL CORTE (DÍA 6)", fmts["kpi_hdr"])

    ws.merge_range("D4:F4", "SP terminados reales al corte", fmts["kpi_lbl"])
    ws.write_formula("G4", "=INDEX(E12:E22,MATCH(B5,A12:A22,0))", fmts["kpi_val_int"], fila_corte["terminados_acum"])

    ws.merge_range("D5:F5", "SP restantes reales al corte", fmts["kpi_lbl"])
    ws.write_formula("G5", "=INDEX(F12:F22,MATCH(B5,A12:A22,0))", fmts["kpi_val_int"], fila_corte["restantes_real"])

    ws.merge_range("D6:F6", "Desviación al corte (Real - Ideal)", fmts["kpi_lbl"])
    ws.write_formula("G6", "=INDEX(H12:H22,MATCH(B5,A12:A22,0))", fmts["kpi_val_signed1"], fila_corte["desviacion"])

    ws.merge_range("D7:F7", "Burn rate real D1–D6 (SP/día)", fmts["kpi_lbl"])
    ws.write_formula("G7", "=G4/B5", fmts["kpi_val_dec2"], round(burn_rate_d1_d6, 4))

    ws.merge_range("D8:F8", "Máxima ventaja (MIN desviación)", fmts["kpi_lbl"])
    ws.write_formula("G8", "=MIN(H12:H22)", fmts["kpi_val_signed1"], min(x["desviacion"] for x in filas))

    ws.merge_range("D9:F9", "Peor desvío (MAX desviación)", fmts["kpi_lbl"])
    ws.write_formula("G9", "=MAX(H12:H22)", fmts["kpi_val_signed1"], max(x["desviacion"] for x in filas))

    # Bloque KPI Resumen Card 2 + Auditoria DoD (H3:K9)
    ws.merge_range("H3:K3", "SEMÁFOROS, RENDIMIENTO Y AUDITORÍA DoD (ramaFRANKI vs. main)", fmts["kpi_hdr"])

    cnt_adel = sum(1 for x in filas if x["semaforo"] == "Adelantado")
    cnt_ritm = sum(1 for x in filas if x["semaforo"] == "En ritmo")
    cnt_atra = sum(1 for x in filas if x["semaforo"] == "Atrasado")
    cnt_crit = sum(1 for x in filas if x["semaforo"] == "Crítico")

    ws.merge_range("H4:I4", 'Días "Adelantado"', fmts["kpi_lbl"])
    ws.write_formula("J4", '=COUNTIF(I12:I22,"Adelantado")', fmts["kpi_val_int"], cnt_adel)
    ws.write("K4", "Ventaja > 2 SP bajo la ideal (Días 1–5 reales + Día 9 proy.)", fmts["kpi_note"])

    ws.merge_range("H5:I5", 'Días "En ritmo"', fmts["kpi_lbl"])
    ws.write_formula("J5", '=COUNTIF(I12:I22,"En ritmo")', fmts["kpi_val_int"], cnt_ritm)
    ws.write("K5", "Desviación entre -2 y 0 SP (Día 0, Corte Día 6, Días 8 y 10)", fmts["kpi_note"])

    ws.merge_range("H6:I6", 'Días "Atrasado" / "Crítico"', fmts["kpi_lbl"])
    ws.write_formula("J6", '=COUNTIF(I12:I22,"Atrasado")+COUNTIF(I12:I22,"Crítico")', fmts["kpi_val_int"], cnt_atra + cnt_crit)
    ws.write("K6", "Solo Día 7 (+1.9 SP, feriado 08/12); 0 días en estado Crítico", fmts["kpi_note"])

    ws.merge_range("H7:I7", "Desviación media real (D1–D6)", fmts["kpi_lbl"])
    ws.write_formula("J7", "=AVERAGE(H13:H18)", fmts["kpi_val_signed2"], round(media_desv_d1_d6, 4))
    ws.write("K7", "Ventaja promedio verificada bajo la curva ideal en días 1–6", fmts["kpi_note"])

    ws.merge_range("H8:I8", "Cambio neto de alcance (SP)", fmts["kpi_lbl"])
    ws.write_formula("J8", "=SUM(C12:C22)", fmts["kpi_val_int"], sum(CAMBIOS_ALCANCE_SPRINT6.values()))
    ws.write("K8", "+5 SP el Día 3 por incorporación de SC-16 (DRY CourseForm.vue)", fmts["kpi_note"])

    ws.merge_range("H9:I9", "Auditoría DoD main (07/12)", fmts["dod_lbl"])
    ws.write_formula("J9", "=INDEX(D12:D22,MATCH(B5,A12:A22,0))", fmts["dod_val"], fila_corte["alcance_acum"])
    ws.write("K9", "0 SP integrados en main al 07/12 -> 32 SP pendientes de PR (ramaFRANKI)", fmts["dod_note"])

    # Fila 10: Banner de la tabla diaria (Row index 9)
    ws.set_row(9, 21)
    ws.merge_range("A10:K10", "SERIE DIARIA DE BURNDOWN — SC SPRINT 6 (DÍAS 0 A 10 | REALES D0–D6 vs. PROYECCIÓN D7–D10)", fmts["sec_hdr"])

    # Fila 11: Encabezados de tabla diaria (Row index 10)
    ws.set_row(10, 26)
    headers_daily = [
        "Día",
        "Fecha",
        "Cambio de alcance",
        "Alcance acumulado",
        "SP terminados acum.",
        "SP restantes real",
        "Línea ideal",
        "Desviación",
        "Semáforo",
        "Origen",
        "Evento / Daily Scrum",
    ]
    for col, h in enumerate(headers_daily):
        ws.write(10, col, h, fmts["tbl_hdr"])

    # Filas 12..22: Dias 0..10 (Row indices 11..21)
    for idx, f_data in enumerate(filas):
        r = 11 + idx  # Excel row = 12..22
        er = r + 1
        is_corte = f_data["dia"] == SPRINT6_DIA_CORTE
        zebra = idx % 2 == 1
        ws.set_row(r, 31)

        fmt_int = fmts["corte_int"] if is_corte else (fmts["formula_int_zebra"] if zebra else fmts["formula_int"])
        fmt_date = fmts["corte_date"] if is_corte else (fmts["formula_date_zebra"] if zebra else fmts["formula_date"])
        fmt_edit = fmts["corte_edit_int"] if is_corte else fmts["input_int_edit"]
        fmt_dec1 = fmts["corte_dec1"] if is_corte else (fmts["formula_dec1_zebra"] if zebra else fmts["formula_dec1"])
        fmt_sgn1 = fmts["corte_signed1"] if is_corte else (fmts["formula_signed1_zebra"] if zebra else fmts["formula_signed1"])
        fmt_orig = fmts["corte_txt_center"] if is_corte else (fmts["text_center_zebra"] if zebra else fmts["text_center"])
        fmt_ev = fmts["corte_txt_edit"] if is_corte else fmts["text_edit"]

        # A: Dia (0..10)
        ws.write_number(r, 0, f_data["dia"], fmt_int)
        # B: Fecha =IF(A12=0,$B$3,WORKDAY($B$3,A12-1))
        ws.write_formula(r, 1, f"=IF(A{er}=0,$B$3,WORKDAY($B$3,A{er}-1))", fmt_date, excel_serial(f_data["fecha"]))
        # C: Cambio de alcance (entrada manual editable)
        ws.write_number(r, 2, f_data["cambio_alcance"], fmt_edit)
        # D: Alcance acumulado =$B$6+SUM($C$12:C12)
        ws.write_formula(r, 3, f"=$B$6+SUM($C$12:C{er})", fmt_int, f_data["alcance_acum"])
        # E: SP terminados acum. =SUMIFS('Backlog Sprint 6'!$F$2:$F$9,'Backlog Sprint 6'!$G$2:$G$9,"<="&A12)
        ws.write_formula(
            r,
            4,
            f'=SUMIFS(\'Backlog Sprint 6\'!$F$2:$F$9,\'Backlog Sprint 6\'!$G$2:$G$9,"<="&A{er})',
            fmts["link_int"] if not is_corte else fmts["corte_int"],
            f_data["terminados_acum"],
        )
        # F: SP restantes real =D12-E12
        ws.write_formula(r, 5, f"=D{er}-E{er}", fmt_int, f_data["restantes_real"])
        # G: Linea ideal =$B$6*(1-A12/$B$4)
        ws.write_formula(r, 6, f"=$B$6*(1-A{er}/$B$4)", fmt_dec1, f_data["ideal"])
        # H: Desviacion =F12-G12
        ws.write_formula(r, 7, f"=F{er}-G{er}", fmt_sgn1, f_data["desviacion"])
        # I: Semaforo =IF(H12>$B$8,"Crítico",IF(H12>0,"Atrasado",IF(H12<-2,"Adelantado","En ritmo")))
        ws.write_formula(
            r,
            8,
            f'=IF(H{er}>$B$8,"Crítico",IF(H{er}>0,"Atrasado",IF(H{er}<-2,"Adelantado","En ritmo")))',
            fmts["formula_txt_center"],
            f_data["semaforo"],
        )
        # J: Origen
        ws.write(r, 9, f_data["fuente"], fmt_orig)
        # K: Evento / Daily Scrum
        ws.write(r, 10, f_data["evento"], fmt_ev)

    # Fila 23: Totales / resumen de cierre (Row index 22)
    ws.set_row(22, 30)
    ws.write("A23", "Resumen / Cierre", fmts["total_lbl"])
    ws.write("B23", "10 días hábiles", fmts["total_center"])
    ws.write_formula("C23", "=SUM(C12:C22)", fmts["total_signed_int"], sum(CAMBIOS_ALCANCE_SPRINT6.values()))
    ws.write_formula("D23", "=MAX(D12:D22)", fmts["total_int"], 32)
    ws.write_formula("E23", "=MAX(E12:E22)", fmts["total_int"], 32)
    ws.write_formula("F23", "=MIN(F12:F22)", fmts["total_int"], 0)
    ws.write_formula("G23", "=MIN(G12:G22)", fmts["total_dec1"], 0.0)
    ws.write_formula("H23", "=AVERAGE(H13:H18)", fmts["total_signed2"], round(media_desv_d1_d6, 4))
    ws.write_formula("I23", "=INDEX(I12:I22,MATCH(B5,A12:A22,0))", fmts["total_center"], fila_corte["semaforo"])
    ws.write("J23", "6 reales / 4 proy.", fmts["total_center"])
    ws.write("K23", "Corte 07/12: 22 SP reales (ramaFRANKI), 10 SP restantes, 0 SP en main (PR pend.).", fmts["total_lbl"])

    # Formato condicional en Semaforo (I12:I22)
    ws.conditional_format("I12:I22", {"type": "cell", "criteria": "==", "value": '"Crítico"', "format": fmts["sem_crit"]})
    ws.conditional_format("I12:I22", {"type": "cell", "criteria": "==", "value": '"Atrasado"', "format": fmts["sem_atra"]})
    ws.conditional_format("I12:I22", {"type": "cell", "criteria": "==", "value": '"Adelantado"', "format": fmts["sem_adel"]})
    ws.conditional_format("I12:I22", {"type": "cell", "criteria": "==", "value": '"En ritmo"', "format": fmts["sem_ritm"]})

    # Espaciador fila 24
    ws.set_row(23, 10)

    # Grafico 1 (line): Burndown Chart — SIGC-CUSCO (SC Sprint 6) en A25:G43
    chart1 = wb.add_chart({"type": "line"})
    chart1.add_series(
        {
            "name": "SP restantes real (D0–D6 real, D7–D10 proy.)",
            "categories": "='Burndown Sprint 6'!$A$12:$A$22",
            "values": "='Burndown Sprint 6'!$F$12:$F$22",
            "line": {"color": COLOR_PRIMARY, "width": 2.75},
            "marker": {
                "type": "circle",
                "size": 7,
                "fill": {"color": COLOR_PRIMARY},
                "border": {"color": "#FFFFFF", "width": 1},
            },
            "data_labels": {
                "value": True,
                "position": "above",
                "fill": {"color": "#FFFFFF"},
                "font": {"name": "Calibri", "size": 9.5, "bold": True, "color": COLOR_PRIMARY},
            },
        }
    )
    chart1.add_series(
        {
            "name": "Línea ideal (2.7 SP/día)",
            "categories": "='Burndown Sprint 6'!$A$12:$A$22",
            "values": "='Burndown Sprint 6'!$G$12:$G$22",
            "line": {"color": "#D35400", "width": 2.25, "dash_type": "dash"},
            "marker": {
                "type": "diamond",
                "size": 5,
                "fill": {"color": "#D35400"},
                "border": {"color": "#D35400"},
            },
        }
    )
    chart1.set_title(
        {
            "name": "Burndown Chart — SIGC-CUSCO (SC Sprint 6)",
            "name_font": {"name": "Calibri", "size": 13, "bold": True, "color": COLOR_PRIMARY},
        }
    )
    chart1.set_x_axis(
        {
            "name": "Día hábil del Sprint (0 = Inicio, 6 = Corte 07/12, 10 = Cierre)",
            "name_font": {"name": "Calibri", "size": 10.5, "bold": True},
            "num_font": {"name": "Calibri", "size": 10},
        }
    )
    chart1.set_y_axis(
        {
            "name": "Story Points restantes (SP)",
            "min": 0,
            "max": 35,
            "major_unit": 5,
            "name_font": {"name": "Calibri", "size": 10.5, "bold": True},
            "num_font": {"name": "Calibri", "size": 10},
            "major_gridlines": {"visible": True, "line": {"color": "#E5E8E8"}},
        }
    )
    chart1.set_legend({"position": "bottom", "font": {"name": "Calibri", "size": 10.5}})
    chart1.set_chartarea({"border": {"color": COLOR_BORDER}})
    chart1.set_size({"width": 730, "height": 355})
    ws.insert_chart("A25", chart1, {"x_offset": 4, "y_offset": 4})

    # Grafico 2 (column): Desviacion diaria (Real - Ideal) en SP en H25:K43
    chart2 = wb.add_chart({"type": "column"})
    bar_points = []
    for f_data in filas:
        d = f_data["desviacion"]
        if d > umbral_sp:
            bar_points.append({"fill": {"color": "#C0392B"}})
        elif d > 0:
            bar_points.append({"fill": {"color": "#E67E22"}})
        elif d < -2.0:
            bar_points.append({"fill": {"color": COLOR_SECONDARY}})
        else:
            bar_points.append({"fill": {"color": "#27AE60"}})

    chart2.add_series(
        {
            "name": "Desviación (Real - Ideal)",
            "categories": "='Burndown Sprint 6'!$A$12:$A$22",
            "values": "='Burndown Sprint 6'!$H$12:$H$22",
            "points": bar_points,
            "data_labels": {
                "value": True,
                "num_format": "+0.0;-0.0;0.0",
                "font": {"name": "Calibri", "size": 9.5, "bold": True, "color": "#1C2833"},
            },
        }
    )
    chart2.set_title(
        {
            "name": "Desviación diaria (Real - Ideal) en SP",
            "name_font": {"name": "Calibri", "size": 13, "bold": True, "color": COLOR_PRIMARY},
        }
    )
    chart2.set_x_axis(
        {
            "name": "Día hábil del Sprint",
            "name_font": {"name": "Calibri", "size": 10.5, "bold": True},
            "num_font": {"name": "Calibri", "size": 10},
            "label_position": "low",
        }
    )
    chart2.set_y_axis(
        {
            "name": "SP",
            "min": -14,
            "max": 6,
            "major_unit": 2,
            "name_font": {"name": "Calibri", "size": 10.5, "bold": True},
            "num_font": {"name": "Calibri", "size": 10},
            "major_gridlines": {"visible": True, "line": {"color": "#E5E8E8"}},
        }
    )
    chart2.set_legend({"none": True})
    chart2.set_chartarea({"border": {"color": COLOR_BORDER}})
    chart2.set_size({"width": 735, "height": 355})
    ws.insert_chart("H25", chart2, {"x_offset": 8, "y_offset": 4})

    ws.print_area("A1:K43")


# ---------------------------------------------------------------------------
# HOJA 5: Historico Sprints
# ---------------------------------------------------------------------------
def build_hoja_historico(wb: xlsxwriter.Workbook, fmts: dict) -> None:
    ws = wb.add_worksheet("Historico Sprints")
    configure_page(ws, landscape=True, fit_w=1, fit_h=1)

    widths = [24, 18, 24, 15, 15, 15, 16, 16, 16, 46]
    for col, w in enumerate(widths):
        ws.set_column(col, col, w)

    ws.set_row(0, 30)
    ws.merge_range("A1:J1", "HISTÓRICO DE VELOCIDAD Y CUMPLIMIENTO — SIGC-CUSCO (SPRINTS 4 A 6)", fmts["banner"])
    ws.set_row(1, 19)
    ws.merge_range(
        "A2:J2",
        "Evolución comparativa multi-sprint (Jira Sprint 4, simulación Lab 08, entregas reales en Git main Sprint 5 y SC Sprint 6)",
        fmts["subtitle"],
    )

    # Tabla 1: Comparativa Historico Sprints (A4:J12)
    ws.set_row(3, 22)
    ws.merge_range("A4:J4", "1. COMPARATIVA MULTI-SPRINT (COMPROMETIDO, ALCANCE FINAL, VELOCIDAD Y CUMPLIMIENTO)", fmts["sec_hdr"])
    ws.set_row(4, 26)
    headers_h = [
        "Sprint / Escenario",
        "Periodo",
        "Fuente de evidencia",
        "Comprometido (SP)",
        "Alcance final (SP)",
        "Velocidad (SP)",
        "Cumplimiento (V/C)",
        "Cumplimiento final",
        "Tipo",
        "Observación verificada",
    ]
    for col, h in enumerate(headers_h):
        ws.write(4, col, h, fmts["tbl_hdr"])

    for idx, item in enumerate(HISTORICO_SPRINTS):
        r = 5 + idx  # Excel rows 6..10
        er = r + 1
        zebra = idx % 2 == 1
        ws.set_row(r, 28)

        ws.write(r, 0, item["sprint"], fmts["lbl"])
        ws.write(r, 1, item["periodo"], fmts["text_center_zebra"] if zebra else fmts["text_center"])
        ws.write(r, 2, item["fuente"], fmts["text_zebra"] if zebra else fmts["text"])

        # Valores D, E, F: enlaces vivos donde corresponde
        if idx == 2:  # SC Sprint 5 (Real main) -> velocidad vinculada al desglose SUM(E17:E23) = E24
            ws.write_number(r, 3, item["comprometido"], fmts["input_int"])
            ws.write_number(r, 4, item["alcance_final"], fmts["input_int"])
            ws.write_formula(r, 5, "=E24", fmts["formula_int"], item["velocidad"])
        elif idx == 3:  # SC Sprint 6 (Corte Dia 6) -> vinculos a Burndown Sprint 6
            ws.write_formula(r, 3, "='Burndown Sprint 6'!B6", fmts["link_int"], item["comprometido"])
            ws.write_formula(r, 4, "='Burndown Sprint 6'!D18", fmts["link_int"], item["alcance_final"])
            ws.write_formula(r, 5, "='Burndown Sprint 6'!E18", fmts["link_int"], item["velocidad"])
        elif idx == 4:  # SC Sprint 6 (Proyeccion) -> vinculos a Burndown Sprint 6
            ws.write_formula(r, 3, "='Burndown Sprint 6'!B6", fmts["link_int"], item["comprometido"])
            ws.write_formula(r, 4, "='Burndown Sprint 6'!D22", fmts["link_int"], item["alcance_final"])
            ws.write_formula(r, 5, "='Burndown Sprint 6'!E22", fmts["link_int"], item["velocidad"])
        else:
            ws.write_number(r, 3, item["comprometido"], fmts["input_int"])
            ws.write_number(r, 4, item["alcance_final"], fmts["input_int"])
            ws.write_number(r, 5, item["velocidad"], fmts["input_int"])

        vc = item["velocidad"] / item["comprometido"]
        vaf = item["velocidad"] / item["alcance_final"]
        ws.write_formula(r, 6, f"=F{er}/D{er}", fmts["formula_pct_zebra"] if zebra else fmts["formula_pct"], vc)
        ws.write_formula(r, 7, f"=F{er}/E{er}", fmts["formula_pct_zebra"] if zebra else fmts["formula_pct"], vaf)
        ws.write(r, 8, item["tipo"], fmts["text_center_zebra"] if zebra else fmts["text_center"])
        ws.write(r, 9, item["observacion"], fmts["text_zebra"] if zebra else fmts["text"])

    # Filas 11 y 12: Promedios dinamicos de velocidad real (=AVERAGE(...))
    ws.set_row(10, 23)
    ws.write("A11", "Promedio real (S4, S5 main, S6 corte)", fmts["total_lbl"])
    ws.write("B11", "3 observaciones", fmts["total_center"])
    ws.write("C11", "Solo registros reales", fmts["total_center"])
    ws.write_formula("D11", "=AVERAGE(D6,D8,D9)", fmts["total_dec1"], round((86 + 30 + 27) / 3, 4))
    ws.write_formula("E11", "=AVERAGE(E6,E8,E9)", fmts["total_dec1"], round((86 + 48 + 32) / 3, 4))
    ws.write_formula("F11", "=AVERAGE(F6,F8,F9)", fmts["total_dec1"], round((8 + 31 + 22) / 3, 4))
    ws.write_formula("G11", "=AVERAGE(G6,G8,G9)", fmts["total_pct"], (8 / 86 + 31 / 30 + 22 / 27) / 3)
    ws.write_formula("H11", "=AVERAGE(H6,H8,H9)", fmts["total_pct"], (8 / 86 + 31 / 48 + 22 / 32) / 3)
    ws.write("I11", "Real (3 obs.)", fmts["total_center"])
    ws.write("J11", "Excluye simulación Lab 08 y proyección de cierre Día 10.", fmts["total_lbl"])

    ws.set_row(11, 23)
    ws.write("A12", "Promedio real operativo (S5 + S6 corte)", fmts["total_lbl"])
    ws.write("B12", "2 sprints recientes", fmts["total_center"])
    ws.write("C12", "Git + Tests verificados", fmts["total_center"])
    ws.write_formula("D12", "=AVERAGE(D8:D9)", fmts["total_dec1"], round((30 + 27) / 2, 4))
    ws.write_formula("E12", "=AVERAGE(E8:E9)", fmts["total_dec1"], round((48 + 32) / 2, 4))
    ws.write_formula("F12", "=AVERAGE(F8:F9)", fmts["total_dec1"], round((31 + 22) / 2, 4))
    ws.write_formula("G12", "=AVERAGE(G8:G9)", fmts["total_pct"], (31 / 30 + 22 / 27) / 2)
    ws.write_formula("H12", "=AVERAGE(H8:H9)", fmts["total_pct"], (31 / 48 + 22 / 32) / 2)
    ws.write("I12", "Referencia S7", fmts["total_center"])
    ws.write("J12", "Capacidad sugerida para SC Sprint 7: 26–28 SP (estabilizada).", fmts["total_lbl"])

    # Tabla 2: Desglose real de las 7 historias de Sprint 5 en main (A15:J24)
    ws.set_row(14, 22)
    ws.merge_range("A15:J15", "2. DESGLOSE VERIFICADO — SC SPRINT 5 REAL EN RAMA MAIN (PR #3 Y PR #4 = 31 SP)", fmts["sec_hdr"])
    ws.set_row(15, 24)
    ws.write("A16", "Clave", fmts["tbl_hdr"])
    ws.write("B16", "Historia", fmts["tbl_hdr"])
    ws.merge_range("C16:D16", "Resumen de la historia", fmts["tbl_hdr_left"])
    ws.write("E16", "SP", fmts["tbl_hdr"])
    ws.write("F16", "Fecha merge", fmts["tbl_hdr"])
    ws.merge_range("G16:H16", "Responsable", fmts["tbl_hdr_left"])
    ws.merge_range("I16:J16", "Evidencia Git (main)", fmts["tbl_hdr_left"])

    for idx, (clave, hu, resumen, resp, sp, fecha_m, evid) in enumerate(SPRINT5_REAL_MAIN_HISTORIAS):
        r = 16 + idx  # Excel rows 17..23
        zebra = idx % 2 == 1
        ws.set_row(r, 21)
        ws.write(r, 0, clave, fmts["text_center_zebra"] if zebra else fmts["text_center"])
        ws.write(r, 1, hu, fmts["text_center_zebra"] if zebra else fmts["text_center"])
        ws.merge_range(r, 2, r, 3, resumen, fmts["text_zebra"] if zebra else fmts["text"])
        ws.write_number(r, 4, sp, fmts["input_int"])
        ws.write(r, 5, fecha_m, fmts["text_center_zebra"] if zebra else fmts["text_center"])
        ws.merge_range(r, 6, r, 7, resp, fmts["text_zebra"] if zebra else fmts["text"])
        ws.merge_range(r, 8, r, 9, evid, fmts["text_zebra"] if zebra else fmts["text"])

    ws.set_row(23, 23)
    ws.write("A24", "TOTAL", fmts["total_lbl"])
    ws.write_formula("B24", "=COUNTA(A17:A23)", fmts["total_hist_cnt"], len(SPRINT5_REAL_MAIN_HISTORIAS))
    ws.merge_range("C24:D24", "Historias cerradas e integradas en main (SC Sprint 5)", fmts["total_lbl"])
    ws.write_formula("E24", "=SUM(E17:E23)", fmts["total_int"], sum(x[4] for x in SPRINT5_REAL_MAIN_HISTORIAS))
    ws.write("F24", "18/11/2026", fmts["total_center"])
    ws.merge_range("G24:H24", "Yaranga, Aldo", fmts["total_center"])
    ws.merge_range("I24:J24", "PR #3 (13 SP) + PR #4 (18 SP) = 31 SP reales", fmts["total_lbl"])

    # Grafico nativo de Excel (column): Evolucion de Velocidad — SIGC-CUSCO (Sprints 4 a 6)
    chart = wb.add_chart({"type": "column"})
    chart.add_series(
        {
            "name": "Comprometido (SP)",
            "categories": "='Historico Sprints'!$A$6:$A$10",
            "values": "='Historico Sprints'!$D$6:$D$10",
            "fill": {"color": "#A9CCE3"},
            "border": {"color": COLOR_SECONDARY},
            "data_labels": {"value": True, "font": {"name": "Calibri", "size": 9, "bold": True, "color": "#2C3E50"}},
        }
    )
    chart.add_series(
        {
            "name": "Velocidad Real / Proyectada (SP)",
            "categories": "='Historico Sprints'!$A$6:$A$10",
            "values": "='Historico Sprints'!$F$6:$F$10",
            "fill": {"color": COLOR_PRIMARY},
            "border": {"color": COLOR_PRIMARY},
            "data_labels": {"value": True, "font": {"name": "Calibri", "size": 9, "bold": True, "color": COLOR_PRIMARY}},
        }
    )
    chart.set_title(
        {
            "name": "Evolución de Velocidad — SIGC-CUSCO (Sprints 4 a 6)",
            "name_font": {"name": "Calibri", "size": 12, "bold": True, "color": COLOR_PRIMARY},
        }
    )
    chart.set_x_axis({"name": "Sprint / Escenario", "name_font": {"name": "Calibri", "size": 9.5, "bold": True}, "num_font": {"name": "Calibri", "size": 9}})
    chart.set_y_axis({"name": "Story Points (SP)", "min": 0, "max": 95, "major_unit": 10, "name_font": {"name": "Calibri", "size": 9.5, "bold": True}, "num_font": {"name": "Calibri", "size": 9}, "major_gridlines": {"visible": True, "line": {"color": "#E5E8E8"}}})
    chart.set_legend({"position": "bottom", "font": {"name": "Calibri", "size": 9.5}})
    chart.set_chartarea({"border": {"color": COLOR_BORDER}})
    chart.set_size({"width": 980, "height": 340})
    ws.insert_chart("A26", chart, {"x_offset": 12, "y_offset": 6})

    ws.print_area("A1:J44")


def main() -> Path:
    resumen = validar()
    out_dir = SCRIPT_DIR.parent / "excel"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "Burndown_SIGC_CUSCO_Sprint6.xlsx"

    wb = xlsxwriter.Workbook(str(out_path))
    wb.set_calc_mode("auto")
    wb.set_properties(
        {
            "title": "Laboratorio 11: Burndown Chart — SIGC-CUSCO (SC Sprint 6)",
            "subject": "Seguimiento ágil de Sprint 6 - MDSJ / UNSAAC 2026-II",
            "author": "Equipo SIGC-CUSCO (Choquenaira, Yaranga, Ccama)",
            "company": "UNSAAC - Ingeniería de Software I",
            "comments": "Generado desde fuente única datos_lab11.py con fórmulas vivas OOXML.",
        }
    )
    fmts = build_formats(wb)

    build_hoja_instrucciones(wb, fmts)
    build_hoja_ejemplo_guia(wb, fmts)
    build_hoja_backlog(wb, fmts)
    build_hoja_burndown(wb, fmts)
    build_hoja_historico(wb, fmts)

    wb.close()
    print(f"OK Excel generado: {out_path}")
    print(f"OK Resumen datos_lab11: {resumen}")
    return out_path


if __name__ == "__main__":
    main()
