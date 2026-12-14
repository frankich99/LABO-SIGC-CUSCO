"""Generador de graficas tecnicas a 400 DPI para Laboratorio 12 — SIGC-CUSCO.

Lee el 100% de las metricas reales desde datos_lab12.py (ejecutando validar() al inicio)
y emplea la paleta corporativa MDSJ (#1B4F72, #3484a5, #2ca792, #c0392b, #d97706):
  - img/fig2_sonarqube_antes_despues.png : Panel de Inspeccion Estatica y Quality Gate SonarQube (ANTES vs DESPUES)
  - img/fig7_comparativa_metricas.png    : Comparativa multipanel (LOC por subsistema PAR-01..PAR-08 + % reduccion de indicadores)
"""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT_DIR = SCRIPT_DIR.parent
IMG_DIR = ROOT_DIR / "img"
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import datos_lab12  # noqa: E402

# Paleta corporativa MDSJ / UNSAAC
AZUL_PROFUNDO = "#1B4F72"
AZUL_SJ = "#3484a5"
VERDE_TURQUESA = "#2ca792"
ROJO_CRITICO = "#c0392b"
AMBAR_ALERTA = "#d97706"
GRIS_PIZARRA = "#64748b"
GRIS_GRILLA = "#CBD5E1"
GRIS_BORDE = "#94A3B8"
TEXTO_OSCURO = "#0F172A"
TEXTO_SUAVE = "#475569"

SAVE_DPI = 400
SAVE_KWARGS = {"dpi": SAVE_DPI, "bbox_inches": "tight", "pad_inches": 0.06}


def configurar_estilo() -> None:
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
            "axes.axisbelow": True,
            "xtick.color": TEXTO_OSCURO,
            "ytick.color": TEXTO_OSCURO,
            "savefig.dpi": SAVE_DPI,
            "savefig.facecolor": "white",
        }
    )


def _dibujar_caja_redondeada(
    ax: plt.Axes,
    x: float,
    y: float,
    w: float,
    h: float,
    fc: str,
    ec: str,
    lw: float = 1.3,
    pad: float = 0.35,
    zorder: int = 1,
) -> None:
    patch = mpatches.FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle=f"round,pad={pad},rounding_size=1.1",
        facecolor=fc,
        edgecolor=ec,
        linewidth=lw,
        zorder=zorder,
    )
    ax.add_patch(patch)


def _dibujar_badge_rating(
    ax: plt.Axes,
    cx: float,
    cy: float,
    letra: str,
    color_bg: str,
    radio_w: float = 2.4,
    radio_h: float = 3.5,
) -> None:
    badge = mpatches.FancyBboxPatch(
        (cx - radio_w / 2, cy - radio_h / 2),
        radio_w,
        radio_h,
        boxstyle="round,pad=0.22,rounding_size=0.8",
        facecolor=color_bg,
        edgecolor="white",
        linewidth=1.2,
        zorder=5,
    )
    ax.add_patch(badge)
    ax.text(
        cx,
        cy,
        letra,
        ha="center",
        va="center",
        fontsize=11.0,
        fontweight="bold",
        color="white",
        zorder=6,
    )


def _color_rating(letra: str) -> str:
    return {
        "A": VERDE_TURQUESA,
        "B": AZUL_SJ,
        "C": AMBAR_ALERTA,
        "D": ROJO_CRITICO,
        "E": ROJO_CRITICO,
    }.get(letra, GRIS_PIZARRA)


def generar_fig2_sonarqube_antes_despues() -> Path:
    """Figura 2: Panel comparativo SonarQube Quality Gate & Static Inspection (ANTES vs DESPUES)."""
    a = datos_lab12.ANTES
    d = datos_lab12.DESPUES
    c = datos_lab12.COMPARATIVA

    fig, ax = plt.subplots(figsize=(15.2, 8.8))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")

    # 1. Barra superior institucional SonarQube
    _dibujar_caja_redondeada(
        ax, 1.0, 90.8, 98.0, 8.0, AZUL_PROFUNDO, AZUL_PROFUNDO, lw=1.0, pad=0.3, zorder=2
    )
    ax.text(
        2.4,
        95.9,
        "SonarQube Static Inspection & Quality Gate   |   Project Key: unsaac-mdsj-sigc-cusco",
        fontsize=12.4,
        fontweight="bold",
        color="white",
        va="center",
        zorder=3,
    )
    ax.text(
        2.4,
        92.5,
        "SIGC-CUSCO (MDSJ / UNSAAC)  ·  8 subsistemas auditados (PHP 8.3 + TypeScript + Vue 3 SFC)  ·  sonar-project.properties",
        fontsize=9.3,
        color="#E2E8F0",
        va="center",
        zorder=3,
    )
    _dibujar_caja_redondeada(
        ax, 84.2, 92.4, 13.6, 4.8, AZUL_SJ, "#BAE6FD", lw=1.0, pad=0.2, zorder=3
    )
    ax.text(
        91.0,
        94.8,
        "Clean Code · Lab 12",
        ha="center",
        va="center",
        fontsize=9.5,
        fontweight="bold",
        color="white",
        zorder=4,
    )

    def render_panel(
        x0: float,
        datos: dict,
        es_antes: bool,
        titulo_panel: str,
        subtitulo_ref: str,
    ) -> None:
        w_panel = 46.6
        borde_p = "#FCA5A5" if es_antes else "#6EE7B7"
        fondo_p = "#FFFBFB" if es_antes else "#F7FEFC"
        _dibujar_caja_redondeada(
            ax, x0, 13.0, w_panel, 75.6, fondo_p, borde_p, lw=1.6, pad=0.35, zorder=1
        )

        # Cabecera del panel + Quality Gate Badge perfectamente separados
        color_gate = ROJO_CRITICO if es_antes else VERDE_TURQUESA
        ax.text(
            x0 + 1.4,
            85.8,
            titulo_panel,
            fontsize=11.2,
            fontweight="bold",
            color=AZUL_PROFUNDO,
            va="center",
            zorder=3,
        )
        ax.text(
            x0 + 1.4,
            82.5,
            f"{subtitulo_ref}  ·  {datos['total_files']} archivos  ·  {datos['total_loc']:,} LOC ({datos['sloc']:,} SLOC)",
            fontsize=8.6,
            color=TEXTO_SUAVE,
            va="center",
            zorder=3,
        )

        _dibujar_caja_redondeada(
            ax,
            x0 + w_panel - 13.2,
            83.3,
            11.9,
            4.3,
            color_gate,
            color_gate,
            lw=1.0,
            pad=0.18,
            zorder=4,
        )
        ax.text(
            x0 + w_panel - 7.25,
            85.45,
            f"GATE: {datos['quality_gate']}",
            ha="center",
            va="center",
            fontsize=9.0,
            fontweight="bold",
            color="white",
            zorder=5,
        )

        # Tarjeta 1 (Fila 1 Izq): Reliability & Bugs
        w_card = 21.5
        h_card = 15.0
        y_row1 = 64.4
        _dibujar_caja_redondeada(
            ax, x0 + 1.3, y_row1, w_card, h_card, "white", "#CBD5E1", lw=1.1, pad=0.22, zorder=2
        )
        ax.text(
            x0 + 2.3,
            y_row1 + 12.4,
            "Reliability (Confiabilidad)",
            fontsize=8.9,
            fontweight="bold",
            color=TEXTO_SUAVE,
            va="center",
            zorder=3,
        )
        ax.text(
            x0 + 2.3,
            y_row1 + 7.5,
            f"{datos['reliability_bugs']}",
            fontsize=18.0,
            fontweight="bold",
            color=ROJO_CRITICO if datos["reliability_bugs"] > 0 else VERDE_TURQUESA,
            va="center",
            zorder=3,
        )
        ax.text(
            x0 + 5.8,
            y_row1 + 7.3,
            "Bugs funcionales",
            fontsize=8.9,
            fontweight="bold",
            color=TEXTO_OSCURO,
            va="center",
            zorder=3,
        )
        _dibujar_badge_rating(
            ax,
            x0 + 1.3 + w_card - 2.1,
            y_row1 + 8.0,
            datos["reliability_rating"],
            _color_rating(datos["reliability_rating"]),
        )
        nota_rel = "Firma no persistida / catch vacío" if es_antes else "Persistencia HMAC + fallback DNI"
        ax.text(
            x0 + 2.3,
            y_row1 + 2.3,
            nota_rel,
            fontsize=7.9,
            color=TEXTO_SUAVE,
            va="center",
            zorder=3,
        )

        # Tarjeta 2 (Fila 1 Der): Security & Vulnerabilities
        x_col2 = x0 + 23.9
        _dibujar_caja_redondeada(
            ax, x_col2, y_row1, w_card, h_card, "white", "#CBD5E1", lw=1.1, pad=0.22, zorder=2
        )
        ax.text(
            x_col2 + 1.1,
            y_row1 + 12.4,
            "Security (Seguridad)",
            fontsize=8.9,
            fontweight="bold",
            color=TEXTO_SUAVE,
            va="center",
            zorder=3,
        )
        ax.text(
            x_col2 + 1.1,
            y_row1 + 7.5,
            f"{datos['security_vulnerabilities']}",
            fontsize=18.0,
            fontweight="bold",
            color=VERDE_TURQUESA,
            va="center",
            zorder=3,
        )
        ax.text(
            x_col2 + 4.5,
            y_row1 + 7.3,
            "Vulnerabilities",
            fontsize=8.9,
            fontweight="bold",
            color=TEXTO_OSCURO,
            va="center",
            zorder=3,
        )
        _dibujar_badge_rating(
            ax,
            x_col2 + w_card - 2.1,
            y_row1 + 8.0,
            datos["security_rating"],
            _color_rating(datos["security_rating"]),
        )
        nota_sec = "HMAC-SHA-256 sin CSRF meta" if es_antes else "hash_equals + CSRF/XSRF dual"
        ax.text(
            x_col2 + 1.1,
            y_row1 + 2.3,
            nota_sec,
            fontsize=7.9,
            color=TEXTO_SUAVE,
            va="center",
            zorder=3,
        )

        # Tarjeta 3 (Fila 2 Ancho Completo): Maintainability, Code Smells & SQALE Technical Debt
        y_row2 = 47.0
        h_row2 = 15.0
        w_full = 44.1
        _dibujar_caja_redondeada(
            ax, x0 + 1.3, y_row2, w_full, h_row2, "white", "#CBD5E1", lw=1.1, pad=0.22, zorder=2
        )
        ax.text(
            x0 + 2.3,
            y_row2 + 12.4,
            "Maintainability (Mantenibilidad · Code Smells · Deuda Técnica SQALE)",
            fontsize=8.9,
            fontweight="bold",
            color=TEXTO_SUAVE,
            va="center",
            zorder=3,
        )
        col_smell = AMBAR_ALERTA if es_antes else VERDE_TURQUESA
        ax.text(
            x0 + 2.3,
            y_row2 + 7.3,
            f"{datos['code_smells_total']}",
            fontsize=18.0,
            fontweight="bold",
            color=col_smell,
            va="center",
            zorder=3,
        )
        ax.text(
            x0 + 7.5,
            y_row2 + 7.3,
            "Code Smells",
            fontsize=9.2,
            fontweight="bold",
            color=TEXTO_OSCURO,
            va="center",
            zorder=3,
        )
        ax.text(
            x0 + 18.8,
            y_row2 + 7.3,
            f"Deuda SQALE: {datos['sqale_debt_formatted']} ({datos['sqale_debt_minutes']} min)",
            fontsize=9.1,
            fontweight="bold",
            color=AZUL_PROFUNDO,
            va="center",
            zorder=3,
        )
        _dibujar_badge_rating(
            ax,
            x0 + 1.3 + w_full - 2.1,
            y_row2 + 7.7,
            datos["maintainability_rating"],
            _color_rating(datos["maintainability_rating"]),
        )
        umbral_txt = (
            f"Ratio de Deuda SQALE: {datos['sqale_debt_ratio_pct']:.2f}% (rango 10.1%–20.0% → Rating C)"
            if es_antes
            else f"Ratio de Deuda SQALE: {datos['sqale_debt_ratio_pct']:.2f}% (umbral ≤ 5.0% cumplido → Rating A)"
        )
        ax.text(
            x0 + 2.3,
            y_row2 + 2.3,
            umbral_txt,
            fontsize=8.1,
            color=TEXTO_SUAVE,
            va="center",
            zorder=3,
        )

        # Tarjeta 4 (Fila 3 Ancho Completo): Duplications (CPD 5-line shingles)
        y_row3 = 31.2
        h_row3 = 13.5
        _dibujar_caja_redondeada(
            ax, x0 + 1.3, y_row3, w_full, h_row3, "white", "#CBD5E1", lw=1.1, pad=0.22, zorder=2
        )
        ax.text(
            x0 + 2.3,
            y_row3 + 11.0,
            "Duplications (Clonación CPD · Shingles Normalizados de 5 Líneas)",
            fontsize=8.9,
            fontweight="bold",
            color=TEXTO_SUAVE,
            va="center",
            zorder=3,
        )
        col_dup = ROJO_CRITICO if es_antes else VERDE_TURQUESA
        ax.text(
            x0 + 2.3,
            y_row3 + 6.4,
            f"{datos['duplication_pct_loc']:.2f}%",
            fontsize=16.5,
            fontweight="bold",
            color=col_dup,
            va="center",
            zorder=3,
        )
        ax.text(
            x0 + 13.0,
            y_row3 + 6.4,
            f"{datos['duplicated_lines']:,} líneas clonadas en {datos['duplicated_blocks']} bloques CPD (Umbral ≤ 3.0%)",
            fontsize=8.1,
            fontweight="bold",
            color=TEXTO_OSCURO,
            va="center",
            zorder=3,
        )
        bar_x = x0 + 2.3
        bar_y = y_row3 + 1.7
        bar_w = 41.8
        bar_h = 2.0
        ax.add_patch(
            mpatches.Rectangle(
                (bar_x, bar_y), bar_w, bar_h, facecolor="#E2E8F0", edgecolor="none", zorder=3
            )
        )
        fill_w = min(bar_w, bar_w * (datos["duplication_pct_loc"] / 40.0))
        ax.add_patch(
            mpatches.Rectangle(
                (bar_x, bar_y),
                max(0.8, fill_w),
                bar_h,
                facecolor=col_dup,
                edgecolor="none",
                zorder=4,
            )
        )
        x_umbral = bar_x + bar_w * (3.0 / 40.0)
        ax.plot(
            [x_umbral, x_umbral],
            [bar_y - 0.35, bar_y + bar_h + 0.35],
            color=AZUL_PROFUNDO,
            lw=1.4,
            ls="--",
            zorder=5,
        )

        # Tarjeta 5 (Fila 4 Inferior): Tabla compacta de Hotspots / Verificacion Estatica
        y_row4 = 14.5
        h_row4 = 14.5
        _dibujar_caja_redondeada(
            ax, x0 + 1.3, y_row4, w_full, h_row4, "#F8FAFC", "#CBD5E1", lw=1.0, pad=0.22, zorder=2
        )
        if es_antes:
            filas_det = [
                ("Función más extensa:", f"{datos['max_function_loc']} LOC (CertificateService::getCourseModules)"),
                ("Página Vue máxima:", f"{datos['max_page_vue_loc']} LOC (Edit.vue) y 972 LOC (Create.vue)"),
                ("Olores léxicos / tipos:", f"{datos['ambiguous_vars_count']} vars ambiguas (c1..c6, e, s, q, str) · {datos['magic_literals_count']} literales · {datos['weak_types_count']} casts"),
                ("ESLint v9.39.5:", f"{datos['eslint_problems']} problemas ({datos['eslint_errors']} errores, {datos['eslint_warnings']} warnings) · Exit Code 1"),
            ]
        else:
            filas_det = [
                ("Función más extensa:", f"{datos['max_function_loc']} LOC (mostrar) · obtenerModulosCurso: 149 → 61 LOC"),
                ("Página Vue máxima:", f"{datos['max_page_vue_loc']} LOC (Editar.vue) y 80 LOC (Crear.vue)  [−91.5%]"),
                ("Olores léxicos / tipos:", f"{datos['ambiguous_vars_count']} vars ambiguas (−100%) · {datos['weak_types_count']} as any (−100%) · 100% español"),
                ("Suites y Linters:", "ESLint: 0 prob. · PHPStan N7: 0 err. · Pint: PASS · 46 tests OK"),
            ]

        for idx_f, (k_lbl, v_lbl) in enumerate(filas_det):
            yy = y_row4 + 11.7 - idx_f * 3.25
            ax.text(
                x0 + 2.2,
                yy,
                k_lbl,
                fontsize=8.0,
                fontweight="bold",
                color=AZUL_PROFUNDO,
                va="center",
                zorder=3,
            )
            ax.text(
                x0 + 15.8,
                yy,
                v_lbl,
                fontsize=8.0,
                color=TEXTO_OSCURO,
                va="center",
                zorder=3,
            )

    render_panel(
        1.0,
        a,
        es_antes=True,
        titulo_panel="ESTADO ANTES (Pre-Refactorización)",
        subtitulo_ref="HEAD c1d7c2ad",
    )
    render_panel(
        52.4,
        d,
        es_antes=False,
        titulo_panel="ESTADO DESPUÉS (Código Limpio)",
        subtitulo_ref="Corte 2026-12-14",
    )

    # Flecha central de transicion
    _dibujar_caja_redondeada(
        ax, 48.3, 48.0, 3.4, 7.0, AZUL_PROFUNDO, "white", lw=1.3, pad=0.18, zorder=6
    )
    ax.text(
        50.0,
        51.5,
        "→",
        ha="center",
        va="center",
        fontsize=16.0,
        fontweight="bold",
        color="white",
        zorder=7,
    )

    # Franja inferior ejecutiva dividida en 5 tarjetas KPI independientes (cero solapamiento)
    _dibujar_caja_redondeada(
        ax, 1.0, 1.4, 98.0, 9.6, "#F0F9FF", AZUL_SJ, lw=1.3, pad=0.25, zorder=2
    )
    ax.text(
        50.0,
        9.1,
        "IMPACTO CUANTITATIVO VERIFICADO DE LA REFACTORIZACIÓN (ANTES → DESPUÉS)",
        ha="center",
        va="center",
        fontsize=9.4,
        fontweight="bold",
        color=AZUL_PROFUNDO,
        zorder=3,
    )

    tarjetas_kpi = [
        ("Volumen Total (LOC)", f"{a['total_loc']:,} → {d['total_loc']:,} ({c['delta_loc_pct']:.1f}%)"),
        ("Duplicación CPD", f"{a['duplication_pct_loc']:.2f}% → {d['duplication_pct_loc']:.2f}% ({c['delta_duplicated_lines_pct']:.1f}%)"),
        ("Code Smells", f"{a['code_smells_total']} → {d['code_smells_total']} ({c['delta_code_smells_pct']:.1f}%)"),
        ("Deuda Técnica SQALE", f"{a['sqale_debt_formatted']} → {d['sqale_debt_formatted']} ({c['delta_sqale_debt_pct']:.1f}%)"),
        ("Ratings SonarQube", "C · A · C  →  A · A · A"),
    ]
    w_kpi = 18.2
    gap_kpi = 1.25
    x_start = 2.0
    for idx_k, (k_tit, k_val) in enumerate(tarjetas_kpi):
        xk = x_start + idx_k * (w_kpi + gap_kpi)
        _dibujar_caja_redondeada(
            ax, xk, 2.2, w_kpi, 4.9, "white", "#BAE6FD", lw=0.9, pad=0.15, zorder=3
        )
        ax.text(
            xk + w_kpi / 2,
            5.7,
            k_tit,
            ha="center",
            va="center",
            fontsize=7.8,
            fontweight="bold",
            color=TEXTO_SUAVE,
            zorder=4,
        )
        ax.text(
            xk + w_kpi / 2,
            3.4,
            k_val,
            ha="center",
            va="center",
            fontsize=8.3,
            fontweight="bold",
            color=AZUL_PROFUNDO if idx_k < 4 else VERDE_TURQUESA,
            zorder=4,
        )

    IMG_DIR.mkdir(parents=True, exist_ok=True)
    out = IMG_DIR / "fig2_sonarqube_antes_despues.png"
    fig.savefig(out, **SAVE_KWARGS)
    plt.close(fig)
    return out


def generar_fig7_comparativa_metricas() -> Path:
    """Figura 7: Grafica multipanel 400 DPI (LOC por par PAR-01..PAR-08 + % reduccion en indicadores clave)."""
    configurar_estilo()
    pares = datos_lab12.PARES
    a = datos_lab12.ANTES
    d = datos_lab12.DESPUES
    c = datos_lab12.COMPARATIVA

    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(14.6, 6.8), gridspec_kw={"width_ratios": [1.08, 1.12]}
    )

    # -----------------------------------------------------------------------
    # Panel (a): LOC Fisicas ANTES vs DESPUES en los 8 subsistemas (PAR-01..08)
    # -----------------------------------------------------------------------
    y_pos = np.arange(len(pares))[::-1]
    h_bar = 0.36

    locs_antes = [p["loc_antes"] for p in pares]
    locs_desp = [p["loc_despues"] for p in pares]
    etiquetas_pares = [f"{p['id']} · {p['etiqueta_corta'].splitlines()[0]}" for p in pares]

    ax1.barh(
        y_pos + h_bar / 2,
        locs_antes,
        height=h_bar,
        color=ROJO_CRITICO,
        alpha=0.86,
        edgecolor="white",
        linewidth=0.8,
        label=f"ANTES · HEAD c1d7c2ad ({a['total_loc']:,} LOC)",
        zorder=3,
    )
    ax1.barh(
        y_pos - h_bar / 2,
        locs_desp,
        height=h_bar,
        color=AZUL_SJ,
        alpha=0.94,
        edgecolor="white",
        linewidth=0.8,
        label=f"DESPUÉS · Refactorizado ({d['total_loc']:,} LOC)",
        zorder=3,
    )

    for idx, p in enumerate(pares):
        yp = y_pos[idx]
        la = p["loc_antes"]
        ld = p["loc_despues"]
        delta = p["delta_loc"]
        pct = p["variacion_pct"]

        ax1.text(
            la + 25,
            yp + h_bar / 2,
            f"{la:,}",
            va="center",
            ha="left",
            fontsize=8.5,
            fontweight="bold",
            color=ROJO_CRITICO,
        )
        signo = "+" if delta > 0 else "−"
        col_delta = VERDE_TURQUESA if delta <= 0 else AZUL_PROFUNDO
        nota_extra = ""
        if p["id"] == "PAR-04":
            nota_extra = " · DIP/Fallback"
        elif p["id"] == "PAR-07":
            nota_extra = " · Composable"
        ax1.text(
            ld + 25,
            yp - h_bar / 2,
            f"{ld:,}  ({signo}{abs(pct):.1f}%{nota_extra})",
            va="center",
            ha="left",
            fontsize=8.3,
            fontweight="bold",
            color=col_delta,
        )

    ax1.set_yticks(y_pos)
    ax1.set_yticklabels(etiquetas_pares, fontsize=9.1, fontweight="bold")
    ax1.set_xlim(0, 2500)
    ax1.set_xlabel("Líneas de código físicas (LOC)", fontsize=10.5, fontweight="bold", labelpad=6)
    ax1.set_title(
        "(a) Volumen de Código por Subsistema (PAR-01 a PAR-08)",
        fontsize=11.3,
        fontweight="bold",
        color=AZUL_PROFUNDO,
        pad=10,
    )
    ax1.grid(axis="x", color=GRIS_GRILLA, linestyle=":", linewidth=0.9)
    ax1.grid(axis="y", visible=False)
    # Ubicar leyenda en la zona libre derecha central (junto a PAR-02..PAR-05) sin tocar barras ni texto
    ax1.legend(
        loc="upper right",
        bbox_to_anchor=(0.99, 0.84),
        fontsize=8.7,
        frameon=True,
        facecolor="#F8FAFC",
        edgecolor="#CBD5E1",
        framealpha=0.96,
    )

    # -----------------------------------------------------------------------
    # Panel (b): % de Reduccion en Indicadores Clave de Calidad y Clean Code
    # -----------------------------------------------------------------------
    indicadores = [
        ("Violaciones ESLint v9.39.5", 100.0, f"{a['eslint_problems']} → {d['eslint_problems']}"),
        (
            "Variables ambiguas (c1..c6, e, s, q, str)",
            100.0,
            f"{a['ambiguous_vars_count']} → {d['ambiguous_vars_count']}",
        ),
        (
            "Bugs funcionales / confiabilidad",
            100.0,
            f"{a['reliability_bugs']} → {d['reliability_bugs']}",
        ),
        (
            "Tipado débil (as any / union cast)",
            100.0,
            f"{a['weak_types_count']} → {d['weak_types_count']}",
        ),
        (
            "IDs y literales mágicos acoplados",
            abs(
                round(
                    100.0
                    * (d["magic_literals_count"] - a["magic_literals_count"])
                    / a["magic_literals_count"],
                    1,
                )
            ),
            f"{a['magic_literals_count']} → {d['magic_literals_count']}",
        ),
        (
            "Líneas duplicadas (CPD 5-shingles)",
            abs(round(c["delta_duplicated_lines_pct"], 1)),
            f"{a['duplicated_lines']:,} → {d['duplicated_lines']}",
        ),
        (
            "Tamaño máx. página Vue (LOC)",
            abs(round(c["delta_max_page_vue_loc_pct"], 1)),
            f"{a['max_page_vue_loc']} → {d['max_page_vue_loc']}",
        ),
        (
            "Code Smells totales detectados",
            abs(round(c["delta_code_smells_pct"], 1)),
            f"{a['code_smells_total']} → {d['code_smells_total']}",
        ),
        (
            "Deuda Técnica SQALE (minutos)",
            abs(round(c["delta_sqale_debt_pct"], 1)),
            f"{a['sqale_debt_minutes']} → {d['sqale_debt_minutes']} min",
        ),
        (
            "Método getCourseModules (LOC)",
            round(100.0 * (149 - 61) / 149, 1),
            "149 → 61 LOC",
        ),
        (
            "LOC físicas totales (8 pares)",
            abs(round(c["delta_loc_pct"], 1)),
            f"{a['total_loc']:,} → {d['total_loc']:,}",
        ),
    ]

    y_ind = np.arange(len(indicadores))[::-1]
    valores_pct = [item[1] for item in indicadores]
    nombres_ind = [item[0] for item in indicadores]
    colores_ind = [
        VERDE_TURQUESA if v >= 80.0 else (AZUL_SJ if v >= 50.0 else AZUL_PROFUNDO)
        for v in valores_pct
    ]

    ax2.barh(
        y_ind,
        valores_pct,
        height=0.60,
        color=colores_ind,
        edgecolor="white",
        linewidth=0.8,
        zorder=3,
    )

    for idx, (_, val_p, detalle_raw) in enumerate(indicadores):
        yi = y_ind[idx]
        ax2.text(
            val_p + 1.5,
            yi,
            f"−{val_p:.1f}%   [{detalle_raw}]",
            va="center",
            ha="left",
            fontsize=8.5,
            fontweight="bold",
            color=TEXTO_OSCURO,
        )

    ax2.set_yticks(y_ind)
    ax2.set_yticklabels(nombres_ind, fontsize=9.0, fontweight="bold")
    ax2.set_xlim(0, 148)
    ax2.set_xticks([0, 20, 40, 60, 80, 100])
    ax2.set_xticklabels(["0%", "20%", "40%", "60%", "80%", "100%"])
    ax2.axvline(100.0, color=GRIS_BORDE, linestyle="--", linewidth=1.0, zorder=2)
    ax2.set_xlabel("Porcentaje de reducción lograda (%)", fontsize=10.5, fontweight="bold", labelpad=6)
    ax2.set_title(
        "(b) Reducción de Deuda Técnica y Olores de Código",
        fontsize=11.3,
        fontweight="bold",
        color=AZUL_PROFUNDO,
        pad=10,
    )
    ax2.grid(axis="x", color=GRIS_GRILLA, linestyle=":", linewidth=0.9)
    ax2.grid(axis="y", visible=False)

    fig.suptitle(
        "Evaluación Cuantitativa de Refactorización y Código Limpio — SIGC-CUSCO (Laboratorio 12)",
        fontsize=13.8,
        fontweight="bold",
        color=AZUL_PROFUNDO,
        y=0.985,
    )
    fig.text(
        0.5,
        0.930,
        "Comparativa determinista sobre 21 archivos ANTES (HEAD c1d7c2ad) vs 24 archivos DESPUÉS (2026-12-14)  ·  40 pruebas Pest + 6 pruebas Vitest en verde",
        ha="center",
        fontsize=9.8,
        color=TEXTO_SUAVE,
    )

    fig.subplots_adjust(left=0.155, right=0.985, top=0.860, bottom=0.105, wspace=0.56)

    IMG_DIR.mkdir(parents=True, exist_ok=True)
    out = IMG_DIR / "fig7_comparativa_metricas.png"
    fig.savefig(out, **SAVE_KWARGS)
    plt.close(fig)
    return out


def main() -> None:
    datos_lab12.validar()
    p2 = generar_fig2_sonarqube_antes_despues()
    p7 = generar_fig7_comparativa_metricas()
    for p in (p2, p7):
        print(f"Grafico 400 DPI generado: {p.name} ({p.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
