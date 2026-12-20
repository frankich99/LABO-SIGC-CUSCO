"""CLI de actualizacion diaria del libro Excel de Burndown Chart (SIGC-CUSCO).

Trabajo Extra del Laboratorio 11: permite inspeccionar el estado del Sprint 6 y
registrar cierres de historias, cambios de alcance y notas del Daily Scrum sin
romper ninguna formula viva OOXML en `Burndown_SIGC_CUSCO_Sprint6.xlsx`.
"""

from __future__ import annotations

import argparse
from datetime import date, datetime, timedelta
from pathlib import Path
import sys

import openpyxl

DEFAULT_EXCEL = Path(__file__).resolve().parent.parent / "excel" / "Burndown_SIGC_CUSCO_Sprint6.xlsx"


def _workday_excel(inicio: date, dia_sprint: int) -> date:
    """Replica =IF(A=0,$B$3,WORKDAY($B$3,A-1))."""
    if dia_sprint <= 1:
        return inicio
    actual = inicio
    avanzados = 0
    objetivo = dia_sprint - 1
    while avanzados < objetivo:
        actual += timedelta(days=1)
        if actual.weekday() < 5:
            avanzados += 1
    return actual


def _to_date(val) -> date:
    if isinstance(val, datetime):
        return val.date()
    if isinstance(val, date):
        return val
    return date(2026, 11, 30)


def calcular_estado_en_memoria(wb_formulas: openpyxl.Workbook) -> dict:
    """Calcula la tabla completa desde las celdas manuales para vista previa exacta."""
    ws_bl = wb_formulas["Backlog Sprint 6"]
    ws_bd = wb_formulas["Burndown Sprint 6"]

    fecha_inicio = _to_date(ws_bd["B3"].value)
    duracion = int(ws_bd["B4"].value)
    dia_corte = int(ws_bd["B5"].value)
    umbral_pct = float(ws_bd["B7"].value)

    historias = []
    for r in range(2, 10):
        clave = ws_bl.cell(r, 1).value
        if not clave:
            continue
        sp_plan = int(ws_bl.cell(r, 5).value or 0)
        sp_final = int(ws_bl.cell(r, 6).value or 0)
        dia_cierre = ws_bl.cell(r, 7).value
        dia_cierre_int = int(dia_cierre) if dia_cierre not in (None, "") else None
        if dia_cierre_int is None:
            estado_din = "Pendiente"
        elif dia_cierre_int <= dia_corte:
            estado_din = "Listo (Real)"
        else:
            estado_din = "Proyectado"

        historias.append(
            {
                "row": r,
                "clave": str(clave),
                "historia": str(ws_bl.cell(r, 2).value or ""),
                "responsable": str(ws_bl.cell(r, 4).value or ""),
                "sp_plan": sp_plan,
                "sp_final": sp_final,
                "dia_cierre": dia_cierre_int,
                "estado_dinamico": estado_din,
                "estado_corte": str(ws_bl.cell(r, 9).value or ""),
            }
        )

    compromiso = sum(h["sp_plan"] for h in historias)
    umbral_sp = round(compromiso * umbral_pct, 2)
    ritmo_ideal = round(compromiso / duracion, 2)

    filas = []
    alcance_acum = compromiso
    for idx in range(0, duracion + 1):
        r = 12 + idx
        dia = int(ws_bd.cell(r, 1).value)
        cambio = int(ws_bd.cell(r, 3).value or 0)
        alcance_acum += cambio
        terminados = sum(
            h["sp_final"]
            for h in historias
            if h["dia_cierre"] is not None and h["dia_cierre"] <= dia
        )
        restantes = alcance_acum - terminados
        ideal = round(compromiso * (1.0 - dia / duracion), 2)
        desv = round(restantes - ideal, 2)
        if desv > umbral_sp:
            sem = "Crítico"
        elif desv > 0:
            sem = "Atrasado"
        elif desv < -2.0:
            sem = "Adelantado"
        else:
            sem = "En ritmo"

        filas.append(
            {
                "row": r,
                "dia": dia,
                "fecha": _workday_excel(fecha_inicio, dia),
                "cambio": cambio,
                "alcance": alcance_acum,
                "terminados": terminados,
                "restantes": restantes,
                "ideal": ideal,
                "desviacion": desv,
                "semaforo": sem,
                "origen": str(ws_bd.cell(r, 10).value or ""),
                "evento": str(ws_bd.cell(r, 11).value or ""),
            }
        )

    return {
        "fecha_inicio": fecha_inicio,
        "duracion": duracion,
        "dia_corte": dia_corte,
        "compromiso": compromiso,
        "umbral_pct": umbral_pct,
        "umbral_sp": umbral_sp,
        "ritmo_ideal": ritmo_ideal,
        "historias": historias,
        "filas": filas,
    }


def imprimir_resumen(estado: dict, archivo: Path) -> None:
    print(f"=== BURNDOWN SIGC-CUSCO (SC Sprint 6) | Archivo: {archivo.name} ===")
    print(
        f"Inicio: {estado['fecha_inicio'].strftime('%d/%m/%Y')} | "
        f"Duración: {estado['duracion']} días | "
        f"Día corte: {estado['dia_corte']} | "
        f"Compromiso: {estado['compromiso']} SP | "
        f"Umbral alerta: {estado['umbral_sp']:.1f} SP ({estado['umbral_pct']*100:.0f}%) | "
        f"Ritmo ideal: {estado['ritmo_ideal']:.1f} SP/día"
    )
    print("-" * 108)
    print(
        f"{'Día':>3} | {'Fecha':^10} | {'ΔAlc':>4} | {'Alc':>4} | {'Term':>4} | "
        f"{'Rest':>4} | {'Ideal':>5} | {'Desv':>6} | {'Semáforo':^10} | {'Origen':<18} | Nota"
    )
    print("-" * 108)
    for f in estado["filas"]:
        marca = "*" if f["dia"] == estado["dia_corte"] else " "
        nota_corta = f["evento"][:34] + ("..." if len(f["evento"]) > 34 else "")
        print(
            f"{marca}{f['dia']:>2} | {f['fecha'].strftime('%d/%m/%Y')} | "
            f"{f['cambio']:>+4d} | {f['alcance']:>4d} | {f['terminados']:>4d} | "
            f"{f['restantes']:>4d} | {f['ideal']:>5.1f} | {f['desviacion']:>+6.1f} | "
            f"{f['semaforo']:^10} | {f['origen']:<18} | {nota_corta}"
        )
    print("-" * 108)
    print("Backlog Sprint 6:")
    for h in estado["historias"]:
        dc = f"Día {h['dia_cierre']}" if h["dia_cierre"] is not None else "Pend."
        print(
            f"  - {h['clave']:<5} ({h['historia']:<7}) | Plan: {h['sp_plan']:>2} | "
            f"Final: {h['sp_final']:>2} | Cierre: {dc:<6} | {h['estado_dinamico']:<12} | {h['responsable']}"
        )


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Actualiza diariamente el libro Excel de Burndown Chart (SIGC-CUSCO)."
    )
    parser.add_argument(
        "--archivo",
        type=Path,
        default=DEFAULT_EXCEL,
        help="Ruta al archivo .xlsx del Burndown Chart.",
    )
    parser.add_argument(
        "--mostrar",
        action="store_true",
        help="Muestra la tabla diaria actual y el estado del Backlog Sprint 6.",
    )
    parser.add_argument(
        "--dia",
        type=int,
        choices=range(0, 11),
        metavar="0..10",
        help="Día hábil del Sprint a actualizar (0..10).",
    )
    parser.add_argument(
        "--clave",
        nargs="+",
        help="Clave(s) Jira cerrada(s) en el día indicado (ej. SC-44 o SC-44 SC-16).",
    )
    parser.add_argument(
        "--cambio-alcance",
        type=int,
        default=None,
        help="Delta de Story Points en el alcance para --dia (ej. 5 o -3).",
    )
    parser.add_argument(
        "--nota",
        type=str,
        default=None,
        help="Nota de Daily Scrum / evento a registrar en la columna K de --dia.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Simula la actualización y muestra el resultado sin modificar el archivo.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv if argv is not None else sys.argv[1:])
    archivo: Path = args.archivo.resolve()
    if not archivo.exists():
        print(f"ERROR: No existe el archivo Excel: {archivo}", file=sys.stderr)
        return 1

    wb = openpyxl.load_workbook(str(archivo), data_only=False)
    hay_cambios = any(
        [
            args.clave is not None,
            args.cambio_alcance is not None,
            args.nota is not None,
        ]
    )

    if not args.mostrar and not hay_cambios:
        # Si no se especifican flags, mostrar resumen por defecto
        args.mostrar = True

    if hay_cambios:
        if args.dia is None:
            print("ERROR: Debe especificar --dia N (0..10) junto con --clave, --cambio-alcance o --nota.", file=sys.stderr)
            return 2

        ws_bl = wb["Backlog Sprint 6"]
        ws_bd = wb["Burndown Sprint 6"]
        fila_dia = 12 + args.dia
        cambios_log: list[str] = []

        # 1) Actualizar cierre de historias en Backlog Sprint 6
        if args.clave:
            mapa_claves = {
                str(ws_bl.cell(r, 1).value).strip().upper(): r
                for r in range(2, 10)
                if ws_bl.cell(r, 1).value
            }
            for raw_clave in args.clave:
                clave = raw_clave.strip().upper()
                if clave not in mapa_claves:
                    print(f"ERROR: Clave '{clave}' no encontrada en Backlog Sprint 6 ({sorted(mapa_claves)}).", file=sys.stderr)
                    return 3
                r_bl = mapa_claves[clave]
                prev_dia = ws_bl.cell(r_bl, 7).value
                ws_bl.cell(r_bl, 7).value = args.dia
                ws_bl.cell(r_bl, 9).value = f"Listo (Día {args.dia} CLI)"
                cambios_log.append(f"Backlog {clave}: Día cierre {prev_dia} -> {args.dia}")

        # 2) Actualizar cambio de alcance en Burndown Sprint 6
        if args.cambio_alcance is not None:
            prev_cambio = ws_bd.cell(fila_dia, 3).value
            ws_bd.cell(fila_dia, 3).value = args.cambio_alcance
            cambios_log.append(f"Burndown Día {args.dia} (C{fila_dia}): Cambio alcance {prev_cambio} -> {args.cambio_alcance}")

        # 3) Actualizar nota diaria y origen
        if args.nota is not None:
            ws_bd.cell(fila_dia, 11).value = args.nota
            cambios_log.append(f"Burndown Día {args.dia} (K{fila_dia}): Nota actualizada")

        # 4) Si se registran datos reales en un dia posterior al corte actual, avanzar dia de corte
        corte_actual = int(ws_bd["B5"].value or 0)
        if args.dia > corte_actual:
            ws_bd["B5"].value = args.dia
            cambios_log.append(f"Parámetro B5 (Día de corte): {corte_actual} -> {args.dia}")
        if str(ws_bd.cell(fila_dia, 10).value or "").startswith("Proyectado"):
            ws_bd.cell(fila_dia, 10).value = f"Real (CLI Día {args.dia})"
            cambios_log.append(f"Burndown Día {args.dia} (J{fila_dia}): Origen -> Real (CLI Día {args.dia})")

        print("Cambios aplicados en memoria:")
        for line in cambios_log:
            print(f"  * {line}")

        estado_nuevo = calcular_estado_en_memoria(wb)
        imprimir_resumen(estado_nuevo, archivo)

        if args.dry_run:
            print("\n[DRY-RUN] Simulación completada. No se modificó ningún archivo.")
        else:
            wb.save(str(archivo))
            print(f"\nOK Archivo guardado conservando fórmulas vivas OOXML: {archivo}")
            print("Nota: Abra en Excel o ejecute probar_excel.ps1 para refrescar los valores cacheados de fórmulas.")
    elif args.mostrar:
        estado = calcular_estado_en_memoria(wb)
        imprimir_resumen(estado, archivo)

    wb.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
