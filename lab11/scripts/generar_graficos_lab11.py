"""Generador de las 6 graficas tecnicas (400 DPI) para Laboratorio 11: Burndown Chart (SIGC-CUSCO).

Lee el 100% de los datos verificados desde datos_lab11.py (ejecutando validar() al inicio)
y produce figuras academicas de alta nitidez optimizadas para impresion en PDF A4.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D

# Asegurar importacion desde la carpeta scripts/
SCRIPT_DIR = Path(__file__).resolve().parent
ROOT_DIR = SCRIPT_DIR.parent
IMG_DIR = ROOT_DIR / "img"
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import datos_lab11  # noqa: E402

# ---------------------------------------------------------------------------
# Paleta institucional MDSJ y estilo academico global (alta nitidez A4)
# ---------------------------------------------------------------------------
AZUL_SJ = "#3484a5"         # Azul San Jeronimo
AZUL_PROFUNDO = "#1B4F72"   # Azul Profundo
VERDE_TURQUESA = "#2ca792"  # Verde Turquesa
ROJO_CRITICO = "#c0392b"    # Rojo Critico
AMBAR_ALERTA = "#d97706"    # Ambar Alerta
GRIS_PIZARRA = "#64748b"    # Gris Pizarra
GRIS_GRILLA = "#CBD5E1"     # Grilla punteada suave
GRIS_BORDE = "#94A3B8"      # Ejes sutiles
TEXTO_OSCURO = "#0F172A"    # Texto principal
TEXTO_SUAVE = "#475569"     # Subtitulos y notas

SAVE_DPI = 400
SAVE_KWARGS = {"dpi": SAVE_DPI, "bbox_inches": "tight", "pad_inches": 0.05}


def fmt_num(val: float, decimales: int = 1, con_signo: bool = False) -> str:
    """Formatea un numero con signo menos tipografico (−) para maxima nitidez."""
    if abs(val) < 1e-9:
        prefijo = "+" if con_signo else ""
        return f"{prefijo}{0.0:.{decimales}f}"
    if val < 0:
        return f"−{abs(val):.{decimales}f}"
    prefijo = "+" if con_signo else ""
    return f"{prefijo}{val:.{decimales}f}"


def configurar_estilo() -> None:
    """Configura parametros tipograficos y visuales de alta legibilidad para LaTeX A4."""
    plt.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["DejaVu Sans"],
            "axes.facecolor": "white",
            "figure.facecolor": "white",
            "axes.edgecolor": GRIS_BORDE,
            "axes.linewidth": 1.1,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.grid": True,
            "grid.color": GRIS_GRILLA,
            "grid.linestyle": ":",
            "grid.linewidth": 0.9,
            "grid.alpha": 0.85,
            "axes.axisbelow": True,
            "axes.titlecolor": TEXTO_OSCURO,
            "axes.labelcolor": TEXTO_OSCURO,
            "xtick.color": TEXTO_OSCURO,
            "ytick.color": TEXTO_OSCURO,
            "xtick.labelsize": 10.5,
            "ytick.labelsize": 10.5,
            "axes.labelsize": 11.5,
            "axes.titlesize": 12.5,
            "legend.frameon": True,
            "legend.facecolor": "white",
            "legend.edgecolor": "#CBD5E1",
            "legend.fontsize": 10.0,
            "savefig.dpi": SAVE_DPI,
            "savefig.facecolor": "white",
        }
    )


def estilizar_eje(ax: plt.Axes) -> None:
    """Aplica acabado limpio a un eje individual."""
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(GRIS_BORDE)
    ax.spines["bottom"].set_color(GRIS_BORDE)
    ax.tick_params(axis="both", length=4.5, width=1.0)


def caja_nota(borde: str, fondo: str = "white", alpha: float = 0.96) -> dict:
    """Estilo homogeneo para cajas de anotacion nitidas."""
    return dict(
        boxstyle="round,pad=0.35",
        facecolor=fondo,
        edgecolor=borde,
        linewidth=1.15,
        alpha=alpha,
    )


# ---------------------------------------------------------------------------
# Figura 1: Los 4 patrones clasicos del Burndown Chart (Parte 1)
# ---------------------------------------------------------------------------
def generar_fig1_patrones() -> Path:
    fig, axes = plt.subplots(2, 2, figsize=(10.0, 7.4), sharex=True, sharey=True)
    dias = np.arange(0, 11)
    ideal = 30.0 * (1.0 - dias / 10.0)

    # (a) En ritmo
    ax = axes[0, 0]
    real_ritmo = np.array([30, 27, 25, 21, 18, 15, 13, 9, 6, 3, 0], dtype=float)
    ax.plot(dias, ideal, linestyle="--", color=GRIS_PIZARRA, lw=2.1, label="Línea ideal")
    ax.plot(
        dias,
        real_ritmo,
        color=VERDE_TURQUESA,
        lw=2.8,
        marker="o",
        markersize=6.6,
        markeredgecolor="white",
        markeredgewidth=1.0,
        label="Curva real",
    )
    ax.fill_between(dias, ideal, real_ritmo, color=VERDE_TURQUESA, alpha=0.11)
    ax.set_title("(a) En ritmo (On Track)", fontweight="bold", fontsize=11.8, pad=9, color=AZUL_PROFUNDO)
    ax.annotate(
        "Seguimiento cercano\na la línea ideal",
        xy=(4.0, 18.2),
        xytext=(7.15, 30.2),
        ha="center",
        va="center",
        fontsize=9.8,
        fontweight="bold",
        color=TEXTO_OSCURO,
        bbox=caja_nota(VERDE_TURQUESA, "#F0FDFA"),
        arrowprops=dict(arrowstyle="->", color=VERDE_TURQUESA, lw=1.6, connectionstyle="arc3,rad=-0.12"),
    )
    ax.annotate(
        "Cierre exacto\nen 0 SP (Día 10)",
        xy=(9.8, 0.35),
        xytext=(2.75, 5.8),
        ha="center",
        va="center",
        fontsize=9.8,
        fontweight="bold",
        color=TEXTO_OSCURO,
        bbox=caja_nota(VERDE_TURQUESA, "white"),
        arrowprops=dict(arrowstyle="->", color=VERDE_TURQUESA, lw=1.5, connectionstyle="arc3,rad=0.08"),
    )
    estilizar_eje(ax)

    # (b) Atrasado
    ax = axes[0, 1]
    real_atraso = np.array([30, 29, 28, 26, 24, 22, 20, 17, 15, 12, 9], dtype=float)
    ax.plot(dias, ideal, linestyle="--", color=GRIS_PIZARRA, lw=2.1)
    ax.plot(
        dias,
        real_atraso,
        color=ROJO_CRITICO,
        lw=2.8,
        marker="o",
        markersize=6.6,
        markeredgecolor="white",
        markeredgewidth=1.0,
    )
    ax.fill_between(dias, ideal, real_atraso, where=(real_atraso >= ideal), color=ROJO_CRITICO, alpha=0.12)
    ax.set_title("(b) Atrasado (Behind Schedule)", fontweight="bold", fontsize=11.8, pad=9, color=ROJO_CRITICO)
    ax.annotate(
        "Curva sobre la ideal\n(ritmo insuficiente)",
        xy=(5.0, 22.4),
        xytext=(7.2, 32.0),
        ha="center",
        va="center",
        fontsize=9.8,
        fontweight="bold",
        color=TEXTO_OSCURO,
        bbox=caja_nota(ROJO_CRITICO, "#FEF2F2"),
        arrowprops=dict(arrowstyle="->", color=ROJO_CRITICO, lw=1.6, connectionstyle="arc3,rad=-0.10"),
    )
    ax.annotate(
        "Saldo sin cerrar\nal fin del Sprint (+9 SP)",
        xy=(9.85, 8.7),
        xytext=(3.15, 5.2),
        ha="center",
        va="center",
        fontsize=9.6,
        fontweight="bold",
        color=TEXTO_OSCURO,
        bbox=caja_nota(ROJO_CRITICO, "white"),
        arrowprops=dict(arrowstyle="->", color=ROJO_CRITICO, lw=1.6, connectionstyle="arc3,rad=0.12"),
    )
    estilizar_eje(ax)

    # (c) Adelantado
    ax = axes[1, 0]
    real_adelanto = np.array([30, 24, 19, 14, 10, 7, 4, 2, 0, 0, 0], dtype=float)
    ax.plot(dias, ideal, linestyle="--", color=GRIS_PIZARRA, lw=2.1)
    ax.plot(
        dias,
        real_adelanto,
        color=AZUL_SJ,
        lw=2.8,
        marker="o",
        markersize=6.6,
        markeredgecolor="white",
        markeredgewidth=1.0,
    )
    ax.fill_between(dias, ideal, real_adelanto, where=(real_adelanto <= ideal), color=AZUL_SJ, alpha=0.12)
    ax.set_title("(c) Adelantado (Ahead of Schedule)", fontweight="bold", fontsize=11.8, pad=9, color=AZUL_SJ)
    ax.annotate(
        "Holgura favorable\n(Real < Ideal)",
        xy=(3.05, 13.5),
        xytext=(2.3, 4.8),
        ha="center",
        va="center",
        fontsize=9.8,
        fontweight="bold",
        color=TEXTO_OSCURO,
        bbox=caja_nota(AZUL_SJ, "#F0F9FF"),
        arrowprops=dict(arrowstyle="->", color=AZUL_SJ, lw=1.6, connectionstyle="arc3,rad=-0.12"),
    )
    ax.annotate(
        "Cierre anticipado\n(0 SP en Día 8)",
        xy=(8.0, 0.9),
        xytext=(7.15, 24.0),
        ha="center",
        va="center",
        fontsize=9.8,
        fontweight="bold",
        color=TEXTO_OSCURO,
        bbox=caja_nota(AZUL_SJ, "white"),
        arrowprops=dict(arrowstyle="->", color=AZUL_SJ, lw=1.6, connectionstyle="arc3,rad=-0.15"),
    )
    estilizar_eje(ax)

    # (d) Bloqueo (meseta) + Cambio de alcance (scope creep)
    ax = axes[1, 1]
    real_bloqueo = np.array([30, 26, 22, 22, 22, 22, 27, 23, 19, 15, 12], dtype=float)
    ax.axvspan(2, 5, color=AMBAR_ALERTA, alpha=0.12, zorder=0)
    ax.plot(dias, ideal, linestyle="--", color=GRIS_PIZARRA, lw=2.1)
    ax.plot(
        dias,
        real_bloqueo,
        color=AMBAR_ALERTA,
        lw=2.8,
        marker="o",
        markersize=6.6,
        markeredgecolor="white",
        markeredgewidth=1.0,
    )
    # Resaltar escalon ascendente (scope creep D5 -> D6)
    ax.plot([5, 6], [22, 27], color=ROJO_CRITICO, lw=3.4, zorder=4)
    ax.scatter([6], [27], color=ROJO_CRITICO, s=68, edgecolor="white", linewidth=1.1, zorder=5)
    ax.set_title("(d) Bloqueo (meseta) + Cambio de alcance", fontweight="bold", fontsize=11.6, pad=9, color=AMBAR_ALERTA)
    ax.annotate(
        "Bloqueo / meseta\n(0 SP quemados D2–D5)",
        xy=(3.5, 21.4),
        xytext=(3.05, 5.2),
        ha="center",
        va="center",
        fontsize=9.6,
        fontweight="bold",
        color=TEXTO_OSCURO,
        bbox=caja_nota(AMBAR_ALERTA, "#FFFBEB"),
        arrowprops=dict(arrowstyle="->", color=AMBAR_ALERTA, lw=1.6, connectionstyle="arc3,rad=-0.12"),
    )
    ax.annotate(
        "Scope creep\n(+5 SP en Día 6)",
        xy=(6.08, 27.3),
        xytext=(8.05, 32.5),
        ha="center",
        va="center",
        fontsize=9.6,
        color=ROJO_CRITICO,
        fontweight="bold",
        bbox=caja_nota(ROJO_CRITICO, "#FEF2F2"),
        arrowprops=dict(arrowstyle="->", color=ROJO_CRITICO, lw=1.7, connectionstyle="arc3,rad=0.15"),
    )
    estilizar_eje(ax)

    # Ejes y etiquetas compartidas
    for r in range(2):
        axes[r, 0].set_ylabel("Trabajo restante (SP)", fontsize=11.0, fontweight="bold")
        for c in range(2):
            axes[r, c].set_xlim(-0.35, 10.45)
            axes[r, c].set_ylim(-1.8, 38.0)
            axes[r, c].set_xticks(range(0, 11, 2))
            axes[r, c].set_yticks(range(0, 35, 5))
            axes[r, c].tick_params(axis="both", labelsize=10.2)
    axes[1, 0].set_xlabel("Día hábil del Sprint", fontsize=11.0, fontweight="bold", labelpad=6)
    axes[1, 1].set_xlabel("Día hábil del Sprint", fontsize=11.0, fontweight="bold", labelpad=6)

    # Titulo general y leyenda compartida en 2 filas limpias
    fig.suptitle(
        "Patrones Clásicos de Interpretación del Burndown Chart",
        fontsize=14.5,
        fontweight="bold",
        color=AZUL_PROFUNDO,
        y=0.985,
    )
    fig.text(
        0.5,
        0.938,
        "Referencia diagnóstica para sprints de 10 días hábiles (compromiso ilustrativo: 30 SP)",
        ha="center",
        fontsize=10.8,
        color=TEXTO_SUAVE,
    )

    legend_handles = [
        Line2D([0], [0], color=GRIS_PIZARRA, lw=2.2, ls="--", label="Línea ideal (30 → 0 SP)"),
        Line2D([0], [0], color=VERDE_TURQUESA, lw=2.8, marker="o", ms=6.5, label="Real: En ritmo"),
        Line2D([0], [0], color=ROJO_CRITICO, lw=2.8, marker="o", ms=6.5, label="Real: Atrasado / Scope creep"),
        Line2D([0], [0], color=AZUL_SJ, lw=2.8, marker="o", ms=6.5, label="Real: Adelantado"),
        Line2D([0], [0], color=AMBAR_ALERTA, lw=2.8, marker="o", ms=6.5, label="Real: Meseta / Bloqueo"),
    ]
    fig.legend(
        handles=legend_handles,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.912),
        ncol=3,
        fontsize=9.8,
        frameon=True,
        facecolor="#F8FAFC",
        edgecolor="#CBD5E1",
        columnspacing=1.5,
        handlelength=2.2,
        labelspacing=0.45,
        borderpad=0.5,
    )

    fig.subplots_adjust(left=0.075, right=0.98, top=0.785, bottom=0.085, wspace=0.12, hspace=0.26)
    out = IMG_DIR / "fig1_patrones_burndown.png"
    fig.savefig(out, **SAVE_KWARGS)
    plt.close(fig)
    return out


# ---------------------------------------------------------------------------
# Figura 2: Ejemplo base de la Guia 11 (Parte 2.1)
# ---------------------------------------------------------------------------
def generar_fig2_ejemplo_guia() -> Path:
    fig, ax = plt.subplots(figsize=(8.8, 5.2))

    proy = datos_lab11.EJEMPLO_GUIA_PROYECCION
    obs = datos_lab11.EJEMPLO_GUIA_DATOS

    dias_todos = [r[0] for r in proy]
    ideal_todos = [r[2] for r in proy]
    dias_obs = [r[0] for r in obs]
    real_obs = [r[1] for r in obs]

    # Zona de proyeccion (Dias 3 a 7)
    ax.axvspan(3.0, 7.35, color="#F0FDFA", alpha=0.85, zorder=0)
    ax.axvline(3.0, color=GRIS_PIZARRA, linestyle=":", linewidth=1.6, zorder=1)
    ax.text(
        5.65,
        34.0,
        "Proyección lineal al ritmo observado\n(Días 4–7)",
        ha="center",
        va="top",
        fontsize=10.4,
        fontweight="bold",
        color=VERDE_TURQUESA,
    )

    # Linea ideal / proyeccion (-5 SP/dia)
    ax.plot(
        dias_todos,
        ideal_todos,
        color=VERDE_TURQUESA,
        linestyle="--",
        linewidth=2.6,
        marker="o",
        markersize=7.2,
        markerfacecolor="white",
        markeredgecolor=VERDE_TURQUESA,
        markeredgewidth=2.0,
        label="Línea ideal / proyección (−5 SP/día)",
        zorder=3,
    )

    # Serie observada de la Guia 11 (Dias 1..3)
    ax.plot(
        dias_obs,
        real_obs,
        color=AZUL_PROFUNDO,
        linestyle="-",
        linewidth=3.0,
        marker="o",
        markersize=7.5,
        markerfacecolor=AZUL_PROFUNDO,
        markeredgecolor="white",
        markeredgewidth=1.4,
        label="Serie observada — Guía 11 (Días 1–3)",
        zorder=4,
    )

    # Etiquetas de valores observados (30, 25, 20) sin interferir con el triangulo de pendiente
    obs_offsets = {1: (0, 14), 2: (-19, -18), 3: (-19, -18)}
    for d, val in zip(dias_obs, real_obs):
        dx, dy = obs_offsets[d]
        ax.annotate(
            f"{val} SP",
            xy=(d, val),
            xytext=(dx, dy),
            textcoords="offset points",
            ha="center",
            va="center",
            fontsize=10.6,
            fontweight="bold",
            color=AZUL_PROFUNDO,
            bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="none", alpha=0.92),
            zorder=5,
        )

    # Etiquetas nitidas en proyeccion (15, 10, 5, 0)
    for d, _, ideal_val, _ in proy[3:]:
        offset_xy = (0, 11) if ideal_val > 0 else (12, 10)
        ax.annotate(
            f"{ideal_val}",
            xy=(d, ideal_val),
            xytext=offset_xy,
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=10.4,
            fontweight="bold",
            color=VERDE_TURQUESA,
            bbox=dict(boxstyle="round,pad=0.14", facecolor="white", edgecolor="none", alpha=0.88),
            zorder=5,
        )

    # Triangulo ilustrativo de pendiente constante (-5 SP / 1 dia) entre D1 y D2
    ax.plot([1.0, 2.0, 2.0], [30.0, 30.0, 25.0], color=AZUL_SJ, linestyle=":", linewidth=1.7, zorder=2)
    ax.annotate(
        "Ritmo constante:\n−5 SP / día",
        xy=(2.03, 27.6),
        xytext=(3.22, 31.4),
        ha="center",
        va="center",
        fontsize=10.2,
        fontweight="bold",
        color=AZUL_PROFUNDO,
        bbox=caja_nota(AZUL_SJ, "#F0F9FF"),
        arrowprops=dict(arrowstyle="->", color=AZUL_SJ, lw=1.6, connectionstyle="arc3,rad=0.12"),
        zorder=6,
    )

    # Nota de cierre proyectado en Dia 7
    ax.annotate(
        "Cierre proyectado:\n0 SP (Día 7)",
        xy=(6.90, 0.78),
        xytext=(5.95, 17.5),
        ha="center",
        va="center",
        fontsize=10.2,
        fontweight="bold",
        color=VERDE_TURQUESA,
        bbox=caja_nota(VERDE_TURQUESA, "white"),
        arrowprops=dict(arrowstyle="->", color=VERDE_TURQUESA, lw=1.6, connectionstyle="arc3,rad=-0.16"),
        zorder=6,
    )

    fig.suptitle(
        "Ejemplo Base de la Guía 11: Burndown Chart y Proyección Lineal",
        fontsize=14.0,
        fontweight="bold",
        color=AZUL_PROFUNDO,
        y=0.985,
    )
    fig.text(
        0.5,
        0.916,
        "Datos base observados (Días 1–3: 30, 25, 20 SP) proyectados a velocidad constante (−5 SP/día)",
        ha="center",
        fontsize=10.5,
        color=TEXTO_SUAVE,
    )

    ax.set_xlabel("Día del Sprint", fontsize=11.5, fontweight="bold", labelpad=6)
    ax.set_ylabel("Puntos de Historia restantes (SP)", fontsize=11.5, fontweight="bold")
    ax.set_xticks(dias_todos)
    ax.set_xticklabels([f"Día {d}" for d in dias_todos], fontsize=10.8)
    ax.tick_params(axis="y", labelsize=10.8)
    ax.set_xlim(0.60, 7.40)
    ax.set_ylim(-2.2, 36.2)
    ax.set_yticks(range(0, 36, 5))

    ax.legend(loc="lower left", frameon=True, facecolor="white", edgecolor="#CBD5E1", fontsize=10.0, framealpha=0.96)
    estilizar_eje(ax)

    fig.subplots_adjust(left=0.095, right=0.975, top=0.855, bottom=0.13)
    out = IMG_DIR / "fig2_ejemplo_guia.png"
    fig.savefig(out, **SAVE_KWARGS)
    plt.close(fig)
    return out


# ---------------------------------------------------------------------------
# Figura 3: Grafico principal — Burndown Chart SIGC-CUSCO (SC Sprint 6)
# ---------------------------------------------------------------------------
def generar_fig3_burndown_sprint6() -> Path:
    filas = datos_lab11.calcular_tabla_burndown_sprint6()
    compromiso = sum(h.sp_plan for h in datos_lab11.BACKLOG_SPRINT6)
    umbral_sp = round(compromiso * datos_lab11.SPRINT6_UMBRAL_PCT, 2)
    dia_corte = datos_lab11.SPRINT6_DIA_CORTE

    dias = np.array([f["dia"] for f in filas], dtype=float)
    ideal = np.array([f["ideal"] for f in filas], dtype=float)
    restantes = np.array([f["restantes_real"] for f in filas], dtype=float)
    etiquetas_x = [f"Día {f['dia']}\n{f['fecha'].strftime('%d/%m')}" for f in filas]

    fig, ax = plt.subplots(figsize=(9.8, 6.1))

    # Zona proyectada sombreada (Dias 6..10)
    ax.axvspan(dia_corte, 10.50, color="#EFF6FF", alpha=0.85, zorder=0)

    # Banda suave de tolerancia +20% (+5.4 SP sobre la ideal)
    banda_sup = ideal + umbral_sp
    ax.fill_between(
        dias,
        ideal,
        banda_sup,
        color="#FEF3C7",
        alpha=0.55,
        zorder=1,
        label=f"Banda de tolerancia +20% (+{umbral_sp:.1f} SP)",
    )
    ax.plot(dias, banda_sup, color=AMBAR_ALERTA, linestyle=":", linewidth=1.5, alpha=0.82, zorder=2)

    # Linea ideal (27.0 -> 0.0 SP)
    ax.plot(
        dias,
        ideal,
        color=GRIS_PIZARRA,
        linestyle="--",
        linewidth=2.3,
        label="Línea ideal (27.0 → 0.0 SP)",
        zorder=2,
    )

    # Linea vertical de corte real en Dia 6 (07/12/2026)
    ax.axvline(dia_corte, color=ROJO_CRITICO, linestyle="-.", linewidth=2.0, zorder=2)
    ax.text(
        dia_corte,
        34.0,
        "Corte real: 07/12/2026",
        ha="center",
        va="center",
        fontsize=10.0,
        fontweight="bold",
        color=ROJO_CRITICO,
        bbox=caja_nota(ROJO_CRITICO, "#FEF2F2", alpha=0.98),
        zorder=6,
    )
    ax.text(
        8.95,
        33.7,
        "Zona proyectada\n(Días 7–10)",
        ha="center",
        va="center",
        fontsize=10.0,
        fontweight="bold",
        style="italic",
        color=AZUL_SJ,
        zorder=5,
    )

    # Serie REAL (D0..D6)
    dias_real = dias[: dia_corte + 1]
    real_obs = restantes[: dia_corte + 1]
    ax.plot(
        dias_real,
        real_obs,
        color=AZUL_PROFUNDO,
        linestyle="-",
        linewidth=3.0,
        marker="o",
        markersize=7.5,
        markerfacecolor=AZUL_PROFUNDO,
        markeredgecolor="white",
        markeredgewidth=1.3,
        label="Serie real verificada (Días 0–6)",
        zorder=4,
    )

    # Serie PROYECTADA (D6..D10)
    dias_proy = dias[dia_corte:]
    proy_vals = restantes[dia_corte:]
    ax.plot(
        dias_proy,
        proy_vals,
        color=AZUL_SJ,
        linestyle="--",
        linewidth=2.7,
        marker="o",
        markersize=7.3,
        markerfacecolor="white",
        markeredgecolor=AZUL_SJ,
        markeredgewidth=2.1,
        label="Serie proyectada (Días 6–10)",
        zorder=4,
    )
    # Reafirmar marcador relleno en D6 (punto de union real -> proyeccion)
    ax.scatter(
        [dia_corte],
        [restantes[dia_corte]],
        color=AZUL_PROFUNDO,
        s=68,
        edgecolor="white",
        linewidth=1.3,
        zorder=5,
    )

    # Etiquetas numericas limpias sobre todos los puntos (D0..D10)
    offsets_pts = {
        0: (0, 13),
        1: (-16, -15),
        2: (14, 13),
        3: (0, -17),
        4: (0, 13),
        5: (0, 13),
        6: (15, -15),
        7: (-16, 13),
        8: (-16, -15),
        9: (0, -17),
        10: (0, -17),
    }
    for f in filas:
        d = f["dia"]
        val = int(f["restantes_real"])
        dx, dy = offsets_pts[d]
        color_txt = AZUL_PROFUNDO if d <= dia_corte else AZUL_SJ
        ax.annotate(
            f"{val}",
            xy=(d, val),
            xytext=(dx, dy),
            textcoords="offset points",
            ha="center",
            va="center",
            fontsize=10.2,
            fontweight="bold",
            color=color_txt,
            bbox=dict(boxstyle="round,pad=0.15", facecolor="white", edgecolor="none", alpha=0.90),
            zorder=5,
        )

    # 5 Anotaciones clave sin solapamientos
    # 1) D2: Commit 3e996df (-11.6 SP)
    ax.annotate(
        "Commit 3e996df\n(−11.6 SP)",
        xy=(1.92, 9.5),
        xytext=(0.90, 2.5),
        ha="center",
        va="center",
        fontsize=9.8,
        fontweight="bold",
        color=AZUL_PROFUNDO,
        bbox=caja_nota(AZUL_PROFUNDO, "#F0F9FF"),
        arrowprops=dict(arrowstyle="->", color=AZUL_PROFUNDO, lw=1.6, connectionstyle="arc3,rad=-0.16"),
        zorder=6,
    )

    # 2) D3: SC-35 cerrada y +5 SP SC-16 (DRY)
    ax.annotate(
        "SC-35 cerrada y\n+5 SP SC-16 (DRY)",
        xy=(3.0, 10.9),
        xytext=(2.90, 29.2),
        ha="center",
        va="center",
        fontsize=9.8,
        fontweight="bold",
        color=AMBAR_ALERTA,
        bbox=caja_nota(AMBAR_ALERTA, "#FFFBEB"),
        arrowprops=dict(arrowstyle="->", color=AMBAR_ALERTA, lw=1.6, connectionstyle="arc3,rad=0.06"),
        zorder=6,
    )

    # 3) D4-D6: Meseta de integracion (WIP local) con soporte visual
    ax.plot([4.0, 4.0, 5.90, 5.90], [8.1, 7.0, 7.0, 8.1], color=GRIS_PIZARRA, lw=1.6, zorder=3)
    ax.annotate(
        "Meseta de integración\n(WIP local D4–D6)",
        xy=(4.90, 6.8),
        xytext=(4.55, 1.7),
        ha="center",
        va="center",
        fontsize=9.8,
        fontweight="bold",
        color=TEXTO_OSCURO,
        bbox=caja_nota(GRIS_PIZARRA, "#F8FAFC"),
        arrowprops=dict(arrowstyle="->", color=GRIS_PIZARRA, lw=1.5, connectionstyle="arc3,rad=-0.08"),
        zorder=6,
    )

    # 4) D7: Feriado 08/12 (+1.9 SP)
    ax.annotate(
        "Feriado 08/12\n(+1.9 SP)",
        xy=(7.07, 10.9),
        xytext=(8.25, 23.6),
        ha="center",
        va="center",
        fontsize=9.8,
        fontweight="bold",
        color=AMBAR_ALERTA,
        bbox=caja_nota(AMBAR_ALERTA, "#FFFBEB"),
        arrowprops=dict(arrowstyle="->", color=AMBAR_ALERTA, lw=1.6, connectionstyle="arc3,rad=0.14"),
        zorder=6,
    )

    # 5) D9: SC-16 + PR a main (0 SP)
    ax.annotate(
        "SC-16 + PR a main\n(0 SP)",
        xy=(9.0, 0.9),
        xytext=(9.05, 13.5),
        ha="center",
        va="center",
        fontsize=9.8,
        fontweight="bold",
        color=VERDE_TURQUESA,
        bbox=caja_nota(VERDE_TURQUESA, "#F0FDFA"),
        arrowprops=dict(arrowstyle="->", color=VERDE_TURQUESA, lw=1.6, connectionstyle="arc3,rad=-0.08"),
        zorder=6,
    )

    # Titulos y ejes
    fig.suptitle(
        "Burndown Chart — SIGC-CUSCO (SC Sprint 6: 30/11–11/12/2026)",
        fontsize=14.5,
        fontweight="bold",
        color=AZUL_PROFUNDO,
        y=0.985,
    )
    fig.text(
        0.5,
        0.930,
        "Compromiso: 27 SP  |  Alcance ajustado (+5 SP SC-16): 32 SP  |  Corte real: Día 6 (07/12/2026, 10 SP restantes)",
        ha="center",
        fontsize=10.5,
        color=TEXTO_SUAVE,
    )

    ax.set_xlabel("Día hábil del Sprint y fecha calendario (2026)", fontsize=11.5, fontweight="bold", labelpad=7)
    ax.set_ylabel("Puntos de Historia restantes (SP)", fontsize=11.5, fontweight="bold")
    ax.set_xticks(dias)
    ax.set_xticklabels(etiquetas_x, fontsize=10.2)
    ax.tick_params(axis="y", labelsize=10.5)
    ax.set_xlim(-0.48, 10.55)
    ax.set_ylim(-3.8, 36.8)
    ax.set_yticks(range(0, 35, 5))

    # Leyenda compartida en 2 filas limpias arriba
    handles, labels = ax.get_legend_handles_labels()
    # Orden logico: Real, Proyectada, Ideal, Banda
    orden = [2, 3, 1, 0]
    fig.legend(
        [handles[i] for i in orden],
        [labels[i] for i in orden],
        loc="upper center",
        bbox_to_anchor=(0.5, 0.902),
        ncol=2,
        fontsize=10.0,
        frameon=True,
        facecolor="#F8FAFC",
        edgecolor="#CBD5E1",
        columnspacing=2.0,
        handlelength=2.4,
        labelspacing=0.45,
        borderpad=0.5,
    )
    estilizar_eje(ax)

    fig.subplots_adjust(left=0.08, right=0.98, top=0.775, bottom=0.145)

    # Rotulo nitido de la banda de tolerancia (+20%) alineado a la pendiente real en pantalla
    p1 = ax.transData.transform((0.0, 27.0))
    p2 = ax.transData.transform((10.0, 0.0))
    angulo_pantalla = float(np.degrees(np.arctan2(p2[1] - p1[1], p2[0] - p1[0])))
    ax.text(
        4.52,
        17.55,
        "Tolerancia +20% (+5.4 SP)",
        fontsize=9.5,
        color="#92400E",
        fontweight="bold",
        rotation=angulo_pantalla,
        rotation_mode="anchor",
        ha="center",
        va="center",
        zorder=3,
    )
    out = IMG_DIR / "fig3_burndown_sprint6.png"
    fig.savefig(out, **SAVE_KWARGS)
    plt.close(fig)
    return out


# ---------------------------------------------------------------------------
# Figura 4: Desviacion diaria Real - Ideal (Dias 0..10)
# ---------------------------------------------------------------------------
def generar_fig4_desviacion() -> Path:
    filas = datos_lab11.calcular_tabla_burndown_sprint6()
    compromiso = sum(h.sp_plan for h in datos_lab11.BACKLOG_SPRINT6)
    umbral_sp = round(compromiso * datos_lab11.SPRINT6_UMBRAL_PCT, 2)
    dia_corte = datos_lab11.SPRINT6_DIA_CORTE

    dias = np.array([f["dia"] for f in filas], dtype=float)
    etiquetas_x = [f"Día {f['dia']}\n{f['fecha'].strftime('%d/%m')}" for f in filas]

    fig, ax = plt.subplots(figsize=(9.6, 5.3))

    # Fondo suave en zona de proyeccion (D7..D10) y banda sobre umbral critico
    ax.axvspan(dia_corte + 0.5, 10.58, color="#EFF6FF", alpha=0.78, zorder=0)
    ax.axhspan(umbral_sp, 9.0, color=ROJO_CRITICO, alpha=0.075, zorder=0)

    # Colores por estado semaforo
    color_estado = {
        "Adelantado": VERDE_TURQUESA,
        "En ritmo": AZUL_SJ,
        "Atrasado": AMBAR_ALERTA,
        "Crítico": ROJO_CRITICO,
    }

    for f in filas:
        d = f["dia"]
        val = f["desviacion"]
        col = color_estado[f["semaforo"]]
        es_proy = d > dia_corte
        if abs(val) < 1e-9:
            # Marcador nitido en y=0 para D0 y D10
            ax.scatter(
                [d],
                [0.0],
                color=col if not es_proy else "white",
                edgecolor=col,
                linewidth=2.2,
                s=76,
                zorder=4,
            )
        else:
            ax.bar(
                d,
                val,
                width=0.62,
                color=col,
                alpha=0.80 if es_proy else 0.94,
                edgecolor=AZUL_PROFUNDO if es_proy else "white",
                linewidth=1.35 if es_proy else 0.9,
                linestyle="--" if es_proy else "-",
                hatch="///" if es_proy else None,
                zorder=3,
            )

    # Linea base 0 y umbral critico +5.4 SP
    ax.axhline(0.0, color=TEXTO_OSCURO, linewidth=1.4, zorder=3)
    ax.axhline(umbral_sp, color=ROJO_CRITICO, linestyle="--", linewidth=2.2, zorder=3)
    ax.text(
        -0.10,
        umbral_sp + 0.55,
        f"Umbral crítico: +{umbral_sp:.1f} SP (20% de {compromiso} SP)",
        ha="left",
        va="bottom",
        fontsize=10.2,
        fontweight="bold",
        color=ROJO_CRITICO,
        bbox=dict(boxstyle="round,pad=0.26", facecolor="white", edgecolor=ROJO_CRITICO, lw=1.0, alpha=0.95),
        zorder=5,
    )

    # Linea vertical de corte entre D6 (real) y D7 (proyectado)
    ax.axvline(dia_corte + 0.5, color=ROJO_CRITICO, linestyle="-.", linewidth=2.0, zorder=2)
    ax.text(
        dia_corte + 0.5,
        -13.1,
        "Corte real 07/12\n← Real  |  Proy. →",
        ha="center",
        va="center",
        fontsize=9.8,
        fontweight="bold",
        color=ROJO_CRITICO,
        bbox=caja_nota(ROJO_CRITICO, "#FEF2F2", alpha=0.97),
        zorder=5,
    )

    # Etiquetas numericas nitidas
    for f in filas:
        d = f["dia"]
        val = f["desviacion"]
        if d == 0:
            texto = "+0.0"
            y_pos = 0.72
            va = "bottom"
        elif d == 10:
            texto = "0.0"
            y_pos = 0.72
            va = "bottom"
        elif val > 0:
            texto = fmt_num(val, 1, con_signo=True)
            y_pos = val + 0.45
            va = "bottom"
        else:
            texto = fmt_num(val, 1, con_signo=False)
            y_pos = val - 0.45
            va = "top"

        ax.text(
            d,
            y_pos,
            texto,
            ha="center",
            va=va,
            fontsize=10.2,
            fontweight="bold",
            color=AMBAR_ALERTA if val > 0 else TEXTO_OSCURO,
            bbox=dict(boxstyle="round,pad=0.14", facecolor="white", edgecolor="none", alpha=0.88),
            zorder=5,
        )

    # Etiqueta discreta para la zona proyectada
    ax.text(
        9.15,
        3.25,
        "Proyección\n(Días 7–10)",
        ha="center",
        va="center",
        fontsize=10.2,
        fontweight="bold",
        style="italic",
        color=AZUL_SJ,
    )

    fig.suptitle(
        "Desviación Diaria del Burndown Chart (Real − Ideal) — SC Sprint 6",
        fontsize=14.2,
        fontweight="bold",
        color=AZUL_PROFUNDO,
        y=0.985,
    )
    fig.text(
        0.5,
        0.924,
        "Valores negativos: ventaja sobre la ideal  |  Valores positivos: atraso (máximo +1.9 SP en feriado 08/12)",
        ha="center",
        fontsize=10.5,
        color=TEXTO_SUAVE,
    )

    ax.set_xlabel("Día hábil del Sprint y fecha calendario (2026)", fontsize=11.4, fontweight="bold", labelpad=6)
    ax.set_ylabel("Desviación: Real − Ideal (SP)", fontsize=11.4, fontweight="bold")
    ax.set_xticks(dias)
    ax.set_xticklabels(etiquetas_x, fontsize=10.2)
    ax.tick_params(axis="y", labelsize=10.5)
    ax.set_xlim(-0.58, 10.58)
    ax.set_ylim(-15.4, 9.0)
    ax.set_yticks(range(-14, 9, 2))

    legend_handles = [
        mpatches.Patch(facecolor=VERDE_TURQUESA, edgecolor="white", label="Adelantado (< −2.0 SP)"),
        mpatches.Patch(facecolor=AZUL_SJ, edgecolor="white", label="En ritmo (−2.0 a 0.0 SP)"),
        mpatches.Patch(facecolor=AMBAR_ALERTA, edgecolor="white", label="Atrasado (> 0.0 SP)"),
        mpatches.Patch(
            facecolor="#E2E8F0",
            edgecolor=AZUL_PROFUNDO,
            linestyle="--",
            hatch="///",
            label="Proyectado (Días 7–10)",
        ),
        Line2D([0], [0], color=ROJO_CRITICO, lw=2.2, ls="--", label="Umbral crítico (+5.4 SP)"),
    ]
    fig.legend(
        handles=legend_handles,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.896),
        ncol=3,
        fontsize=9.8,
        frameon=True,
        facecolor="#F8FAFC",
        edgecolor="#CBD5E1",
        columnspacing=1.4,
        handlelength=2.1,
        labelspacing=0.45,
        borderpad=0.5,
    )
    estilizar_eje(ax)

    fig.subplots_adjust(left=0.085, right=0.98, top=0.755, bottom=0.155)
    out = IMG_DIR / "fig4_desviacion_sprint6.png"
    fig.savefig(out, **SAVE_KWARGS)
    plt.close(fig)
    return out


# ---------------------------------------------------------------------------
# Figura 5: Evolucion de Velocidad Multi-Sprint (SIGC-CUSCO)
# ---------------------------------------------------------------------------
def generar_fig5_velocidad() -> Path:
    hist = datos_lab11.HISTORICO_SPRINTS
    etiquetas = [
        "Sprint 4\n(Jira real)",
        "Sprint 5\n(Sim. Lab 08)",
        "Sprint 5\n(Real main)",
        "Sprint 6\n(Real Día 6)",
        "Sprint 6\n(Proy. Día 10)",
    ]
    compromisos = [item["comprometido"] for item in hist]
    velocidades = [item["velocidad"] for item in hist]
    alcances = [item["alcance_final"] for item in hist]
    cumplimientos = [round(100.0 * v / c, 1) for v, c in zip(velocidades, compromisos)]

    x = np.arange(len(etiquetas))
    w = 0.35
    sep = 0.025

    fig, ax = plt.subplots(figsize=(9.8, 5.6))

    # Barras de compromiso inicial
    ax.bar(
        x - w / 2 - sep,
        compromisos,
        width=w,
        color="#CBD5E1",
        edgecolor=GRIS_PIZARRA,
        linewidth=1.25,
        label="Compromiso inicial (SP)",
        zorder=3,
    )

    # Barras de velocidad / avance diferenciadas por tipo de dato
    colores_vel = [ROJO_CRITICO, AMBAR_ALERTA, AZUL_PROFUNDO, AZUL_PROFUNDO, VERDE_TURQUESA]
    hatches_vel = [None, "///", None, None, "///"]
    estilos_borde = ["-", "--", "-", "-", "--"]

    for i in range(len(etiquetas)):
        ax.bar(
            x[i] + w / 2 + sep,
            velocidades[i],
            width=w,
            color=colores_vel[i],
            alpha=0.85 if hatches_vel[i] else 0.96,
            edgecolor=TEXTO_OSCURO if hatches_vel[i] else "white",
            linewidth=1.15,
            linestyle=estilos_borde[i],
            hatch=hatches_vel[i],
            zorder=3,
        )

    # Linea horizontal de referencia: tope recomendado en Lab 08 (28 SP)
    ax.axhline(28.0, color=ROJO_CRITICO, linestyle="--", linewidth=2.1, zorder=2)
    ax.annotate(
        "Tope recomendado Lab 08: 28 SP",
        xy=(0.48, 28.6),
        xytext=(1.18, 58.0),
        ha="center",
        va="center",
        fontsize=10.0,
        fontweight="bold",
        color=ROJO_CRITICO,
        bbox=caja_nota(ROJO_CRITICO, "#FEF2F2"),
        arrowprops=dict(arrowstyle="->", color=ROJO_CRITICO, lw=1.6, connectionstyle="arc3,rad=0.14"),
        zorder=5,
    )

    # Etiquetas de SP sobre compromiso inicial
    for i, comp in enumerate(compromisos):
        ax.text(
            x[i] - w / 2 - sep,
            comp + 2.0,
            f"{comp} SP",
            ha="center",
            va="bottom",
            fontsize=10.0,
            fontweight="bold",
            color=TEXTO_SUAVE,
            bbox=dict(boxstyle="round,pad=0.15", facecolor="white", edgecolor="none", alpha=0.92),
            zorder=5,
        )

    # Etiquetas de SP + % cumplimiento sobre velocidad / avance
    for i, (vel, pct) in enumerate(zip(velocidades, cumplimientos)):
        y_extra = 2.0
        if i == 3:
            y_extra = 1.6
        ax.text(
            x[i] + w / 2 + sep,
            vel + y_extra,
            f"{vel} SP\n({pct:.1f}%)",
            ha="center",
            va="bottom",
            fontsize=9.8,
            fontweight="bold",
            color=colores_vel[i],
            bbox=dict(boxstyle="round,pad=0.16", facecolor="white", edgecolor="none", alpha=0.94),
            zorder=6,
        )

    # Cuadro resumen en lenguaje natural (zona libre superior derecha)
    media_s5_s6 = round((velocidades[2] + velocidades[3]) / 2.0, 1)
    kpi_txt = (
        "Resumen de velocidad (Sprints 4 a 6)\n"
        f"• Sprint 4: sobrecarga ({compromisos[0]} SP) y Jira sin cierre\n"
        f"• Sprint 5 real (main): {velocidades[2]} SP (PR #3 y #4, alcance {alcances[2]} SP)\n"
        f"• Sprint 6 real (Día 6): {velocidades[3]} SP ({cumplimientos[3]:.1f}% compromiso)\n"
        f"• Promedio real S5–S6 corte: {media_s5_s6:.1f} SP"
    )
    ax.text(
        0.985,
        0.965,
        kpi_txt,
        transform=ax.transAxes,
        ha="right",
        va="top",
        multialignment="left",
        fontsize=9.6,
        color=TEXTO_OSCURO,
        bbox=caja_nota(AZUL_SJ, "#F8FAFC", alpha=0.97),
        linespacing=1.42,
        zorder=5,
    )

    fig.suptitle(
        "Evolución de Velocidad Multi-Sprint — Proyecto SIGC-CUSCO",
        fontsize=14.5,
        fontweight="bold",
        color=AZUL_PROFUNDO,
        y=0.985,
    )
    fig.text(
        0.5,
        0.928,
        "Comparación entre compromiso inicial y velocidad/avance (% sobre compromiso) — Sprints 4, 5 y 6",
        ha="center",
        fontsize=10.5,
        color=TEXTO_SUAVE,
    )

    ax.set_ylabel("Story Points (SP)", fontsize=11.5, fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(etiquetas, fontsize=10.5, fontweight="bold")
    ax.tick_params(axis="y", labelsize=10.5)
    ax.set_xlim(-0.56, 4.62)
    ax.set_ylim(0, 102)
    ax.set_yticks(range(0, 101, 10))

    legend_handles = [
        mpatches.Patch(facecolor="#CBD5E1", edgecolor=GRIS_PIZARRA, label="Compromiso inicial"),
        mpatches.Patch(facecolor=ROJO_CRITICO, edgecolor="white", label="Real: anomalía Jira (S4)"),
        mpatches.Patch(facecolor=AZUL_PROFUNDO, edgecolor="white", label="Real: verificado Git (S5 / S6)"),
        mpatches.Patch(
            facecolor=AMBAR_ALERTA,
            edgecolor=TEXTO_OSCURO,
            linestyle="--",
            hatch="///",
            label="Simulado (Lab 08)",
        ),
        mpatches.Patch(
            facecolor=VERDE_TURQUESA,
            edgecolor=TEXTO_OSCURO,
            linestyle="--",
            hatch="///",
            label="Proyectado (S6 Día 10)",
        ),
    ]
    fig.legend(
        handles=legend_handles,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.900),
        ncol=3,
        fontsize=9.8,
        frameon=True,
        facecolor="#F8FAFC",
        edgecolor="#CBD5E1",
        columnspacing=1.5,
        handlelength=2.1,
        labelspacing=0.45,
        borderpad=0.5,
    )
    estilizar_eje(ax)

    fig.subplots_adjust(left=0.08, right=0.98, top=0.765, bottom=0.13)
    out = IMG_DIR / "fig5_velocidad_multisprint.png"
    fig.savefig(out, **SAVE_KWARGS)
    plt.close(fig)
    return out


# ---------------------------------------------------------------------------
# Figura 7: Evolucion del grafico con actualizacion diaria (4 cortes)
# ---------------------------------------------------------------------------
def generar_fig7_cortes_diarios() -> Path:
    filas = datos_lab11.calcular_tabla_burndown_sprint6()
    dias = np.array([f["dia"] for f in filas], dtype=float)
    ideal = np.array([f["ideal"] for f in filas], dtype=float)
    restantes = np.array([f["restantes_real"] for f in filas], dtype=float)
    dia_corte_real = datos_lab11.SPRINT6_DIA_CORTE

    cortes = [
        {
            "dia": 2,
            "titulo": "(a) Corte Día 2 — 01/12/2026 (Real)",
            "nota": "Commit 3e996df:\ncierran SC-13, SC-34, SC-23\n(−11.6 SP vs. ideal)",
            "nota_xy": (2.06, 10.3),
            "nota_text": (6.45, 24.5),
            "badge_color": VERDE_TURQUESA,
            "proyectado": False,
        },
        {
            "dia": 3,
            "titulo": "(b) Corte Día 3 — 02/12/2026 (Real, +5 SP)",
            "nota": "SC-35 (−5 SP) y\n+5 SP SC-16 (DRY)\n→ meseta en 10 SP",
            "nota_xy": (3.06, 10.3),
            "nota_text": (6.85, 24.5),
            "badge_color": AMBAR_ALERTA,
            "proyectado": False,
        },
        {
            "dia": 6,
            "titulo": "(c) Corte Día 6 — 07/12/2026 (Corte actual)",
            "nota": "Meseta de 4 días\n(WIP local ramaFRANKI)\nHolgura baja a −0.8 SP",
            "nota_xy": (5.0, 10.5),
            "nota_text": (7.15, 24.5),
            "badge_color": AZUL_SJ,
            "proyectado": False,
        },
        {
            "dia": 10,
            "titulo": "(d) Corte Día 10 — 11/12/2026 (Proyectado)",
            "nota": "D7 Feriado (+1.9 SP)\nD8 SC-44 | D9 SC-16+PR\nCierre en 0 SP (32 SP)",
            "nota_xy": (7.0, 10.6),
            "nota_text": (7.10, 24.5),
            "badge_color": VERDE_TURQUESA,
            "proyectado": True,
        },
    ]

    fig, axes = plt.subplots(2, 2, figsize=(10.0, 7.3), sharex=True, sharey=True)

    for ax, cfg in zip(axes.flat, cortes):
        corte = cfg["dia"]
        f_corte = filas[corte]

        # Sombrear futuro o zona proyectada
        if not cfg["proyectado"]:
            ax.axvspan(corte, 10.45, color="#F8FAFC", alpha=0.92, zorder=0)
            if corte == 6:
                ax.axvspan(3, 6, color=AMBAR_ALERTA, alpha=0.11, zorder=0)
        else:
            ax.axvspan(dia_corte_real, 10.45, color="#EFF6FF", alpha=0.88, zorder=0)

        # Linea ideal completa (D0..D10)
        ax.plot(dias, ideal, color=GRIS_PIZARRA, linestyle="--", linewidth=2.1, zorder=2)

        # Curva acumulada hasta el dia de corte
        if not cfg["proyectado"]:
            ax.plot(
                dias[: corte + 1],
                restantes[: corte + 1],
                color=AZUL_PROFUNDO,
                linewidth=2.8,
                marker="o",
                markersize=6.8,
                markerfacecolor=AZUL_PROFUNDO,
                markeredgecolor="white",
                markeredgewidth=1.0,
                zorder=4,
            )
            ax.axvline(corte, color=ROJO_CRITICO, linestyle="-.", linewidth=1.8, zorder=3)
        else:
            # Real D0..D6
            ax.plot(
                dias[: dia_corte_real + 1],
                restantes[: dia_corte_real + 1],
                color=AZUL_PROFUNDO,
                linewidth=2.8,
                marker="o",
                markersize=6.6,
                markerfacecolor=AZUL_PROFUNDO,
                markeredgecolor="white",
                markeredgewidth=1.0,
                zorder=4,
            )
            # Proyectado D6..D10
            ax.plot(
                dias[dia_corte_real:],
                restantes[dia_corte_real:],
                color=AZUL_SJ,
                linestyle="--",
                linewidth=2.6,
                marker="o",
                markersize=6.8,
                markerfacecolor="white",
                markeredgecolor=AZUL_SJ,
                markeredgewidth=1.9,
                zorder=4,
            )
            # Destacar punto D6 (corte real relleno) y D7 (feriado atrasado)
            ax.scatter(
                [dia_corte_real],
                [restantes[dia_corte_real]],
                color=AZUL_PROFUNDO,
                s=60,
                edgecolor="white",
                linewidth=1.1,
                zorder=5,
            )
            ax.scatter([7], [10], color=AMBAR_ALERTA, s=64, edgecolor="white", linewidth=1.1, zorder=5)
            ax.axvline(dia_corte_real, color=ROJO_CRITICO, linestyle="-.", linewidth=1.7, zorder=3)

        # Etiqueta del punto activo de corte
        val_corte = int(f_corte["restantes_real"])
        offset_corte = {
            2: (-25, -14),
            3: (25, -14),
            6: (-25, -14),
            10: (-4, 15),
        }[corte]
        ax.annotate(
            f"{val_corte} SP",
            xy=(corte, val_corte),
            xytext=offset_corte,
            textcoords="offset points",
            ha="center",
            va="center",
            fontsize=10.0,
            fontweight="bold",
            color=AZUL_PROFUNDO if not cfg["proyectado"] else AZUL_SJ,
            bbox=dict(boxstyle="round,pad=0.16", facecolor="white", edgecolor="none", alpha=0.92),
            zorder=5,
        )

        # Nota explicativa de cada corte
        ax.annotate(
            cfg["nota"],
            xy=cfg["nota_xy"],
            xytext=cfg["nota_text"],
            ha="center",
            va="center",
            fontsize=9.6,
            fontweight="bold",
            color=TEXTO_OSCURO,
            bbox=caja_nota(cfg["badge_color"], "white", alpha=0.97),
            arrowprops=dict(arrowstyle="->", color=cfg["badge_color"], lw=1.5, connectionstyle="arc3,rad=-0.12"),
            zorder=6,
        )

        # Pill de estado en zona inferior despejada (debajo de y=0 para 0 choques en D9/D10)
        desv_str = fmt_num(f_corte["desviacion"], 1, con_signo=(f_corte["desviacion"] > 0))
        estado_pill = f"{f_corte['semaforo']}  |  Rest.: {val_corte} SP  |  Desv.: {desv_str} SP"
        ax.text(
            0.03,
            0.04,
            estado_pill,
            transform=ax.transAxes,
            ha="left",
            va="bottom",
            fontsize=9.5,
            fontweight="bold",
            color=TEXTO_OSCURO,
            bbox=caja_nota(cfg["badge_color"], "#F8FAFC", alpha=0.96),
            zorder=5,
        )

        ax.set_title(cfg["titulo"], fontweight="bold", fontsize=11.5, pad=8, color=AZUL_PROFUNDO)
        estilizar_eje(ax)

    # Ejes compartidos con ticks nitidos (>= 10 pt)
    etiquetas_x_cortas = [f"D{f['dia']}" for f in filas]
    for r in range(2):
        axes[r, 0].set_ylabel("SP restantes", fontsize=11.0, fontweight="bold")
        for c in range(2):
            axes[r, c].set_xlim(-0.45, 10.50)
            axes[r, c].set_ylim(-5.4, 32.5)
            axes[r, c].set_xticks(range(0, 11))
            axes[r, c].set_yticks(range(0, 31, 5))
            axes[r, c].tick_params(axis="both", labelsize=10.0)
    axes[1, 0].set_xticklabels(etiquetas_x_cortas, fontsize=10.0)
    axes[1, 1].set_xticklabels(etiquetas_x_cortas, fontsize=10.0)
    axes[1, 0].set_xlabel("Día hábil del Sprint (30/11 – 11/12/2026)", fontsize=10.8, fontweight="bold", labelpad=6)
    axes[1, 1].set_xlabel("Día hábil del Sprint (30/11 – 11/12/2026)", fontsize=10.8, fontweight="bold", labelpad=6)

    fig.suptitle(
        "Evolución del Burndown Chart con Actualización Diaria — SC Sprint 6 (SIGC-CUSCO)",
        fontsize=14.0,
        fontweight="bold",
        color=AZUL_PROFUNDO,
        y=0.985,
    )
    fig.text(
        0.5,
        0.938,
        "Trazabilidad progresiva en 4 cortes del Sprint (compromiso 27 SP → alcance ajustado 32 SP)",
        ha="center",
        fontsize=10.6,
        color=TEXTO_SUAVE,
    )

    legend_handles = [
        Line2D([0], [0], color=GRIS_PIZARRA, lw=2.1, ls="--", label="Línea ideal (27→0 SP)"),
        Line2D([0], [0], color=AZUL_PROFUNDO, lw=2.8, marker="o", ms=6.5, label="Curva real acumulada"),
        Line2D(
            [0],
            [0],
            color=AZUL_SJ,
            lw=2.6,
            ls="--",
            marker="o",
            ms=6.5,
            mfc="white",
            mec=AZUL_SJ,
            mew=1.9,
            label="Proyección (Días 7–10)",
        ),
        Line2D([0], [0], color=ROJO_CRITICO, lw=1.8, ls="-.", label="Línea de corte"),
    ]
    fig.legend(
        handles=legend_handles,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.908),
        ncol=4,
        fontsize=9.8,
        frameon=True,
        facecolor="#F8FAFC",
        edgecolor="#CBD5E1",
        columnspacing=1.3,
        handlelength=2.1,
        borderpad=0.5,
    )

    fig.subplots_adjust(left=0.075, right=0.98, top=0.815, bottom=0.09, wspace=0.11, hspace=0.25)
    out = IMG_DIR / "fig7_cortes_diarios_sprint6.png"
    fig.savefig(out, **SAVE_KWARGS)
    plt.close(fig)
    return out


def main() -> None:
    resumen = datos_lab11.validar()
    print("[OK] datos_lab11.validar():", resumen)
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    configurar_estilo()

    generadores = [
        generar_fig1_patrones,
        generar_fig2_ejemplo_guia,
        generar_fig3_burndown_sprint6,
        generar_fig4_desviacion,
        generar_fig5_velocidad,
        generar_fig7_cortes_diarios,
    ]
    for fn in generadores:
        ruta = fn()
        tam_kb = os.path.getsize(ruta) / 1024.0
        print(f"[GEN] {ruta} ({tam_kb:.1f} KB)")


if __name__ == "__main__":
    main()
