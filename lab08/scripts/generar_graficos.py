"""
Laboratorio 08 - Burndown Chart | SIGC-CUSCO
Genera todas las figuras del informe a partir de los CSV de lab08/burndown/.

Uso:
    python scripts/generar_graficos.py            (desde la carpeta lab08)

Salida: latex/imagenes/*.png
"""
import csv
import sys
from datetime import date, timedelta
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

BASE = Path(__file__).resolve().parent.parent
DATOS = BASE / "burndown"
SALIDA = BASE / "latex" / "imagenes"
SALIDA.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------- estilo
for f in ["/usr/share/texmf/fonts/opentype/public/tex-gyre/texgyretermes-regular.otf",
          "/usr/share/texmf/fonts/opentype/public/tex-gyre/texgyretermes-bold.otf",
          "/usr/share/texmf/fonts/opentype/public/tex-gyre/texgyretermes-italic.otf"]:
    if Path(f).exists():
        font_manager.fontManager.addfont(f)
FUENTE = "TeX Gyre Termes" if any("Termes" in f.name for f in font_manager.fontManager.ttflist) else "serif"

TINTA = "#0b0b0b"
TINTA_2 = "#52514e"
TINTA_3 = "#8a8984"
GRILLA = "#e4e3df"
SUPERFICIE = "#ffffff"
AZUL = "#2a78d6"       # serie real
NARANJA = "#eb6834"    # alcance / alerta
ROJO = "#e34948"       # desviación (atraso)
VERDE = "#008300"      # adelanto
IDEAL = "#8a8984"      # línea ideal (gris, discontinua)

plt.rcParams.update({
    "font.family": FUENTE,
    "font.size": 10.5,
    "axes.edgecolor": TINTA_3,
    "axes.labelcolor": TINTA_2,
    "axes.titlecolor": TINTA,
    "axes.titlesize": 12,
    "axes.titleweight": "bold",
    "axes.titlelocation": "left",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.color": GRILLA,
    "grid.linewidth": 0.8,
    "xtick.color": TINTA_2,
    "ytick.color": TINTA_2,
    "legend.frameon": False,
    "savefig.dpi": 220,
    "savefig.bbox": "tight",
    "figure.facecolor": SUPERFICIE,
})


def leer_csv(nombre):
    with open(DATOS / nombre, encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def dias_habiles(inicio, fin):
    d, out = inicio, []
    while d <= fin:
        if d.weekday() < 5:
            out.append(d)
        d += timedelta(days=1)
    return out


def etiqueta_fecha(d):
    meses = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]
    return f"{d.day:02d}-{meses[d.month - 1]}"


# ======================================================================
# Datos Sprint 5 (con validación cruzada backlog <-> seguimiento diario)
# ======================================================================
seg = leer_csv("sprint5_seguimiento_diario.csv")
backlog5 = leer_csv("sprint5_backlog.csv")
dias = [int(r["dia"]) for r in seg]
restantes = [int(r["sp_restantes"]) for r in seg]
ideal = [float(r["linea_ideal"]) for r in seg]
compromiso = int(seg[0]["sp_restantes"])
assert compromiso == sum(int(r["sp_planificados"]) for r in backlog5), "Compromiso no cuadra con el backlog"

# reconstruir restantes desde el backlog y comparar
recalc, alcance = [], compromiso
for r in seg:
    alcance += int(r["cambio_alcance"])
    hechos = sum(int(b["sp_finales"]) for b in backlog5
                 if b["dia_terminado"] and int(b["dia_terminado"]) <= int(r["dia"]))
    recalc.append(alcance - hechos)
assert recalc == restantes, f"Inconsistencia: {recalc} vs {restantes}"
n = dias[-1]
assert all(abs(ideal[i] - compromiso * (1 - dias[i] / n)) < 1e-9 for i in range(len(dias)))

desviacion = [r - i for r, i in zip(restantes, ideal)]
completados = alcance - restantes[-1]


# ======================================================================
# Figura 1 - Interpretación del Burndown (patrones didácticos)
# ======================================================================
def fig_patrones():
    x = list(range(11))
    ide = [30 - 3 * d for d in x]
    patrones = [
        ("A. Sprint en ritmo", [30, 28, 24, 21, 19, 15, 12, 9, 6, 3, 0],
         "La línea real acompaña a la ideal:\nel equipo cierra lo comprometido."),
        ("B. Equipo atrasado", [30, 30, 29, 28, 26, 25, 23, 20, 17, 14, 11],
         "Real por encima de la ideal:\nquedará trabajo sin terminar."),
        ("C. Equipo adelantado", [30, 25, 21, 16, 13, 9, 6, 3, 0, 0, 0],
         "Real por debajo de la ideal:\nsubestimación o margen para más."),
        ("D. Bloqueo y aumento de alcance", [30, 27, 24, 24, 24, 29, 26, 21, 15, 9, 4],
         "Tramo plano = bloqueo.\nSalto hacia arriba = alcance agregado."),
    ]
    fig, axs = plt.subplots(2, 2, figsize=(9.2, 6.0), sharex=True, sharey=True)
    for ax, (tit, real, nota) in zip(axs.flat, patrones):
        ax.plot(x, ide, ls=(0, (5, 4)), color=IDEAL, lw=1.6, label="Ideal")
        ax.plot(x, real, color=AZUL, lw=2.2, marker="o", ms=4, label="Real")
        ax.fill_between(x, ide, real, where=[r > i for r, i in zip(real, ide)],
                        color=ROJO, alpha=0.10, interpolate=True, lw=0)
        ax.fill_between(x, ide, real, where=[r < i for r, i in zip(real, ide)],
                        color=VERDE, alpha=0.10, interpolate=True, lw=0)
        ax.set_title(tit, fontsize=11)
        ax.text(0.1, 1.0, nota, ha="left", va="bottom", fontsize=9, color=TINTA_2)
        ax.set_ylim(0, 33)
        ax.set_xticks(range(0, 11, 2))
    if "D." in patrones[3][0]:
        axs[1, 1].annotate("bloqueo", xy=(3.5, 24.3), xytext=(4.6, 13), fontsize=8.5, color=TINTA_2,
                           arrowprops=dict(arrowstyle="-", color=TINTA_3, lw=0.8))
        axs[1, 1].annotate("+5 SP", xy=(5, 29), xytext=(6.4, 31.5), fontsize=8.5, color=NARANJA,
                           arrowprops=dict(arrowstyle="-", color=NARANJA, lw=0.8))
    for ax in axs[1]:
        ax.set_xlabel("Día del sprint")
    for ax in axs[:, 0]:
        ax.set_ylabel("Story points restantes")
    h, l = axs[0, 0].get_legend_handles_labels()
    fig.legend(h, l, loc="upper right", ncol=2, bbox_to_anchor=(0.99, 1.02))
    fig.suptitle("Cómo leer un Burndown Chart: cuatro patrones típicos", x=0.01, ha="left",
                 fontweight="bold", fontsize=12.5, y=1.02)
    fig.tight_layout()
    fig.savefig(SALIDA / "fig1_patrones_burndown.png")
    plt.close(fig)


# ======================================================================
# Figura 2 - Ejemplo de la guía (30 -> 25 -> 20)
# ======================================================================
def fig_ejemplo_guia():
    fig, ax = plt.subplots(figsize=(6.4, 3.3))
    x = [0, 1, 2, 3]
    real = [30, 30, 25, 20]   # día 0 = inicio; días 1-3 = datos de la guía (fin del día)
    # La guía da Día 1=30, Día 2=25, Día 3=20 (puntos restantes al cierre de cada día)
    xg = [1, 2, 3]
    yg = [30, 25, 20]
    ax.plot([1, 10], [30, 0], ls=(0, (5, 4)), color=IDEAL, lw=1.6, label="Ideal (30 SP en 10 días)")
    ax.plot(xg, yg, color=AZUL, lw=2.2, marker="o", ms=6, label="Real (datos de la guía)")
    for xi, yi in zip(xg, yg):
        ax.annotate(f"{yi}", (xi, yi), textcoords="offset points", xytext=(0, 8),
                    ha="center", fontsize=9.5, color=TINTA)
    ax.set_xlim(0.5, 10.3)
    ax.set_ylim(0, 34)
    ax.set_xticks(range(1, 11))
    ax.set_xlabel("Día del sprint")
    ax.set_ylabel("Story points restantes")
    ax.legend(loc="upper right")
    ax.set_title("Construcción con los datos de ejemplo de la guía")
    fig.savefig(SALIDA / "fig2_ejemplo_guia.png")
    plt.close(fig)


# ======================================================================
# Figura 3 - Sprint 4 real (Jira)
# ======================================================================
def fig_sprint4_real():
    filas = leer_csv("sprint4_jira_real.csv")
    alcance_jira = sum(int(r["story_points"]) for r in filas)
    alcance_unico = sum(int(r["story_points"]) for r in filas if r["cuenta_en_alcance"] == "si")
    hecho = sum(int(r["story_points"]) for r in filas if r["estado_jira"] == "Listo")
    duplicado = alcance_jira - alcance_unico

    sprint = dias_habiles(date(2026, 10, 26), date(2026, 11, 9))
    extra = dias_habiles(date(2026, 11, 10), date(2026, 11, 16))
    k = len(sprint) - 1
    ide = [alcance_unico * (1 - i / k) for i in range(len(sprint))]
    real = [alcance_unico - hecho] * len(sprint)

    fig, ax = plt.subplots(figsize=(9.2, 4.2))
    xs = list(range(len(sprint)))
    xe = list(range(len(sprint) - 1, len(sprint) + len(extra)))
    ax.axvspan(len(sprint) - 1, xe[-1] + 0.3, color=NARANJA, alpha=0.07, lw=0)
    ax.plot(xs, ide, ls=(0, (5, 4)), color=IDEAL, lw=1.6, label=f"Ideal ({alcance_unico} SP → 0)")
    ax.plot(xs, real, color=AZUL, lw=2.2, marker="o", ms=4.5, label="Real según Jira")
    ax.plot(xe, [alcance_unico - hecho] * len(xe), color=AZUL, lw=2.0, ls=(0, (1.5, 2)),
            marker="o", ms=4.5, mfc="white")
    ax.annotate(f"{alcance_unico - hecho} SP pendientes\n(solo SC-19, 8 SP, en «Listo»)",
                xy=(5, alcance_unico - hecho), xytext=(6.2, 56), fontsize=9, color=TINTA,
                arrowprops=dict(arrowstyle="-", color=TINTA_3, lw=0.8))
    ax.text(len(sprint) - 0.6, 18, "Sprint vencido\n(sigue activo al 16-nov)", fontsize=9,
            color=NARANJA, va="bottom")
    ax.annotate(f"Fin planificado\n09-nov: brecha de {alcance_unico - hecho} SP",
                xy=(k, 0), xytext=(4.4, 2.5), fontsize=9, color=TINTA_2,
                arrowprops=dict(arrowstyle="-", color=TINTA_3, lw=0.8))
    etiquetas = [etiqueta_fecha(d) for d in sprint + extra]
    ax.set_xticks(range(len(etiquetas)))
    ax.set_xticklabels(etiquetas, rotation=45, ha="right", fontsize=8.5)
    ax.set_ylim(0, alcance_unico + 10)
    ax.set_ylabel("Story points restantes")
    ax.legend(loc="upper right")
    ax.set_title(f"SC Sprint 4 (Jira, tablero SC): burndown real con {alcance_unico} SP sin duplicados")
    fig.savefig(SALIDA / "fig3_sprint4_real_jira.png")
    plt.close(fig)
    return dict(alcance_jira=alcance_jira, alcance_unico=alcance_unico, hecho=hecho,
                duplicado=duplicado, n_issues=len(filas))


# ======================================================================
# Figura 4 - Burndown Sprint 5 (ideal vs real)
# ======================================================================
def fig_sprint5():
    fechas = [date.fromisoformat(r["fecha"]) for r in seg]
    fig, ax = plt.subplots(figsize=(9.2, 4.6))
    ax.fill_between(dias, ideal, restantes, where=[r > i for r, i in zip(restantes, ideal)],
                    color=ROJO, alpha=0.09, interpolate=True, lw=0, label="Atraso (real > ideal)")
    ax.plot(dias, ideal, ls=(0, (5, 4)), color=IDEAL, lw=1.6, label="Línea ideal")
    ax.plot(dias, restantes, color=AZUL, lw=2.2, marker="o", ms=5, label="Línea real")
    ax.plot([0], [restantes[0]], marker="s", ms=8, color=AZUL, mfc=AZUL, ls="none")
    # eventos
    ax.annotate("+3 SP: SC-35 re-estimada\n(firma digital, 5 → 8)", xy=(4, 26), xytext=(1.5, 31.8),
                fontsize=9, color=NARANJA, arrowprops=dict(arrowstyle="-", color=NARANJA, lw=0.9))
    ax.annotate("Bloqueo: lector DNI\n(SC-32, OTI MDSJ)", xy=(5, 26), xytext=(5.5, 29.8),
                fontsize=9, color=TINTA_2, arrowprops=dict(arrowstyle="-", color=TINTA_3, lw=0.8))
    ax.annotate("Swarming\nen revisión", xy=(6, 23), xytext=(6.6, 25.2), fontsize=9, color=TINTA_2,
                arrowprops=dict(arrowstyle="-", color=TINTA_3, lw=0.8))
    ax.annotate("5 SP sin terminar\n(SC-13 vuelve al backlog)", xy=(10, 5), xytext=(7.7, 12),
                fontsize=9, color=TINTA, arrowprops=dict(arrowstyle="-", color=TINTA_3, lw=0.8))
    ax.annotate("", xy=(5, 15.3), xytext=(5, 25.7),
                arrowprops=dict(arrowstyle="<->", color=ROJO, lw=1.0, shrinkA=0, shrinkB=0))
    ax.text(4.9, 19.6, "Desviación\nmáx. +11 SP", ha="right", fontsize=9, color=ROJO)
    for d, r in zip(dias, restantes):
        ax.annotate(str(r), (d, r), textcoords="offset points", xytext=(-9, -12), fontsize=8,
                    color=TINTA_2)
    ax.set_xticks(dias)
    ax.set_xticklabels([f"D{d}\n{etiqueta_fecha(f)}" for d, f in zip(dias, fechas)], fontsize=8.5)
    ax.set_xlim(-0.3, 10.4)
    ax.set_ylim(0, 35)
    ax.set_ylabel("Story points restantes")
    ax.legend(loc="lower left", fontsize=9)
    ax.set_title("SC Sprint 5 (16-nov al 27-nov): Burndown Chart, línea ideal vs. real")
    fig.savefig(SALIDA / "fig4_burndown_sprint5.png")
    plt.close(fig)


# ======================================================================
# Figura 5 - Desviación diaria (real - ideal)
# ======================================================================
def fig_desviacion():
    fig, ax = plt.subplots(figsize=(9.2, 3.4))
    umbral = 0.2 * compromiso
    AMARILLO = "#fab219"
    colores = [ROJO if d > umbral else (AMARILLO if d > 0 else VERDE) for d in desviacion]
    ax.bar(dias, desviacion, width=0.62, color=colores, edgecolor="white", linewidth=1.5, zorder=3)
    ax.axhline(umbral, color=ROJO, lw=1.1, ls=(0, (4, 3)))
    ax.text(-0.45, umbral + 0.3, f"Umbral de alerta: 20 % del compromiso = {umbral:.0f} SP",
            ha="left", va="bottom", fontsize=9, color=ROJO)
    ax.axhline(0, color=TINTA_3, lw=0.9)
    for d, v in zip(dias, desviacion):
        ax.annotate(f"{v:+.0f}", (d, v), textcoords="offset points", xytext=(0, 3),
                    ha="center", fontsize=9, color=TINTA)
    ax.set_xticks(dias)
    ax.set_xticklabels([f"D{d}" for d in dias])
    ax.set_ylim(0, 14)
    ax.set_ylabel("SP real − SP ideal")
    ax.set_title("Desviación diaria respecto a la línea ideal (valores positivos = atraso)")
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=AMARILLO, label="Atraso tolerable (≤ 6 SP)"),
                       Patch(color=ROJO, label="Atraso crítico (> 6 SP)")],
              loc="upper left", fontsize=9)
    fig.savefig(SALIDA / "fig5_desviacion_diaria.png")
    plt.close(fig)


# ======================================================================
# Figura 6 - Velocidad del equipo
# ======================================================================
def fig_velocidad(s4):
    fig, ax = plt.subplots(figsize=(6.6, 3.5))
    etiquetas = ["Sprint 4\n(real, Jira)", "Sprint 5\n(escenario simulado)"]
    comp = [s4["alcance_unico"], alcance]
    term = [s4["hecho"], completados]
    x = [0, 1]
    w = 0.34
    ax.bar([i - w / 2 - 0.01 for i in x], comp, width=w, color="#b7d3f6", label="Comprometido (SP)", zorder=3)
    ax.bar([i + w / 2 + 0.01 for i in x], term, width=w, color=AZUL, label="Terminado = velocidad (SP)", zorder=3)
    for i in x:
        ax.annotate(str(comp[i]), (i - w / 2 - 0.01, comp[i]), textcoords="offset points", xytext=(0, 3),
                    ha="center", fontsize=9.5)
        ax.annotate(f"{term[i]}  ({term[i] / comp[i]:.0%})", (i + w / 2 + 0.01, term[i]),
                    textcoords="offset points", xytext=(0, 3), ha="center", fontsize=9.5)
    ax.set_xticks(x)
    ax.set_xticklabels(etiquetas)
    ax.set_ylim(0, 100)
    ax.set_ylabel("Story points")
    ax.grid(axis="x", visible=False)
    ax.legend(loc="upper right", fontsize=9)
    ax.set_title("Velocidad: comprometido vs. terminado")
    fig.savefig(SALIDA / "fig6_velocidad_equipo.png")
    plt.close(fig)


# ======================================================================
# Figura 7 - Actualización diaria (trabajo extra): fotos del gráfico
# ======================================================================
def fig_actualizacion_diaria():
    cortes = [2, 5, 8, 10]
    fig, axs = plt.subplots(1, 4, figsize=(9.6, 2.7), sharey=True)
    for ax, c in zip(axs, cortes):
        ax.plot(dias, ideal, ls=(0, (5, 4)), color=IDEAL, lw=1.3)
        ax.plot(dias[:c + 1], restantes[:c + 1], color=AZUL, lw=2.0, marker="o", ms=3.5)
        dv = desviacion[c]
        ax.set_title(f"Corte del día {c}", fontsize=10.5)
        ax.text(0.3, 2.0, f"Restan {restantes[c]} SP\nDesviación {dv:+.0f} SP", fontsize=8.5,
                color=ROJO if dv > 0.2 * compromiso else TINTA_2)
        ax.set_xticks([0, 5, 10])
        ax.set_xlim(-0.4, 10.4)
        ax.set_ylim(0, 33)
        ax.set_xlabel("Día", fontsize=9)
    axs[0].set_ylabel("SP restantes")
    fig.suptitle("El mismo Burndown actualizado al cierre de cada Daily", x=0.01, ha="left",
                 fontweight="bold", fontsize=12, y=1.04)
    fig.tight_layout()
    fig.savefig(SALIDA / "fig7_actualizacion_diaria.png")
    plt.close(fig)


if __name__ == "__main__":
    fig_patrones()
    fig_ejemplo_guia()
    s4 = fig_sprint4_real()
    fig_sprint5()
    fig_desviacion()
    fig_velocidad(s4)
    fig_actualizacion_diaria()
    print("Sprint 4 (Jira):", s4)
    print("Sprint 5: compromiso", compromiso, "| alcance final", alcance, "| terminado", completados,
          "| restante", restantes[-1])
    print("Desviaciones:", desviacion)
    print("Figuras generadas en", SALIDA)
