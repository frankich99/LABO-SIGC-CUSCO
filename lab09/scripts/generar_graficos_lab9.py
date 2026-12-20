"""Genera una figura legible y las tablas del informe."""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import BoundaryNorm, ListedColormap
import numpy as np

from datos_lab9 import DESCRIPCIONES, IMPACTOS, INDICADORES, RIESGOS, nivel, validar

BASE = Path(__file__).resolve().parents[1]
IMG = BASE / "img"
TEX = BASE / "latex" / "generados"


def escapar(texto):
    reemplazos = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%",
                   "$": r"\$", "#": r"\#", "_": r"\_", "{": r"\{", "}": r"\}",
                   "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}
    return "".join(reemplazos.get(c, c) for c in str(texto))


def guardar(nombre, texto):
    (TEX / nombre).write_text(texto + "\n", encoding="utf-8")


def figura():
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 13})
    fig, ax = plt.subplots(figsize=(11, 6.3), layout="constrained")
    valores = np.outer(np.arange(1, 6), np.arange(1, 6))
    colores = ListedColormap(["#FAFAFA", "#ECECEC", "#D8D8D8", "#BDBDBD"])
    ax.imshow(valores, origin="lower", cmap=colores,
              norm=BoundaryNorm([0.5, 4.5, 9.5, 14.5, 25.5], 4), aspect="auto")
    for p in range(1, 6):
        for i in range(1, 6):
            ids = [r["id"] for r in RIESGOS if r["p"] == p and r["i"] == i]
            etiquetas = "\n".join(" · ".join(ids[j:j+2]) for j in range(0, len(ids), 2))
            etiqueta = "riesgo" if len(ids) == 1 else "riesgos"
            texto = str(p*i) if not ids else f"{p*i} | {len(ids)} {etiqueta}\n{etiquetas}"
            ax.text(i-1, p-1, texto, ha="center", va="center", fontsize=11, linespacing=1.3)
    ax.set_xticks(range(5), [str(i) for i in range(1, 6)])
    ax.set_yticks(range(5), [str(i) for i in range(1, 6)])
    ax.set_xlabel("Impacto", fontsize=14)
    ax.set_ylabel("Probabilidad", fontsize=14)
    ax.set_xticks(np.arange(-0.5, 5, 1), minor=True)
    ax.set_yticks(np.arange(-0.5, 5, 1), minor=True)
    ax.grid(which="minor", color="white", linewidth=2)
    ax.tick_params(which="minor", length=0)
    fig.savefig(IMG / "matriz_riesgos_heatmap.png", dpi=300)
    plt.close(fig)


def tablas():
    conteo = validar()
    guardar("resumen.tex", f"La matriz reúne \\textbf{{22 riesgos}}: "
            f"{conteo['Crítico']} críticos, {conteo['Alto']} altos y {conteo['Medio']} medios.")
    columnas = r"P{1.4cm} P{8.1cm} C{0.45cm} C{0.45cm} C{0.55cm} P{1.35cm} P{12.2cm}"
    lineas = [
        r"\clearpage\newgeometry{margin=1.6cm}\begin{landscape}",
        r"\subsection{Matriz de riesgos}",
        r"\noindent P: probabilidad; I: impacto; S: puntaje. Las medidas indicadas constituyen el plan de mitigación.",
        r"\begingroup\setstretch{1.0}\setlength{\tabcolsep}{3pt}\renewcommand{\arraystretch}{1.12}",
        r"\fontsize{11}{13.2}\selectfont",
        r"\begin{longtable}{" + columnas + "}",
        r"\caption{Matriz de riesgos del SIGC-CUSCO para MDSJ.}\label{tab:matriz}\\",
        r"\toprule ID & Riesgo & P & I & S & Nivel & Mitigación \\ \midrule\endfirsthead",
        r"\multicolumn{7}{l}{\textbf{Matriz de riesgos (continuación)}}\\",
        r"\toprule ID & Riesgo & P & I & S & Nivel & Mitigación \\ \midrule\endhead",
        r"\midrule\multicolumn{7}{r}{Continúa en la siguiente página.}\\\endfoot",
        r"\bottomrule\endlastfoot",
    ]
    for indice, r in enumerate(RIESGOS):
        lineas.append(
            escapar(r["id"]) + " & " + escapar(DESCRIPCIONES[r["id"]])
            + f' & {r["p"]} & {r["i"]} & {r["p"]*r["i"]} & '
            + escapar(nivel(r["p"]*r["i"])) + " & " + escapar(r["mitigacion"])
            + r" \\ \addlinespace[3pt]"
        )
        if indice == 10:
            lineas.append(r"\pagebreak")
    lineas += [r"\end{longtable}\endgroup", r"\end{landscape}\restoregeometry"]
    guardar("matriz_riesgos.tex", "\n".join(lineas))

    acciones = [
        ("TEC-03", "Aldo Yaranga", "Antes de cerrar el acta", "Sincronizar pendientes y revisar rechazos; comprobar reenvío sin duplicados."),
        ("EQP-03", "Todo el equipo", "Antes de cada entrega", "Conciliar requisitos, reglas y presentación institucional con la versión del sistema."),
        ("TMP-02", "Todo el equipo", "En cada planificación", "Eliminar doble conteo y comprometer solo trabajo acorde con la disponibilidad."),
        ("SEG-01", "Franklin; OTI", "Antes de publicar consultas", "Limitar datos visibles y verificar accesos con casos positivos y negativos."),
        ("INF-03", "Franklin; OTI", "Antes del piloto", "Restaurar una copia en un entorno separado y conciliar los registros."),
        ("LEG-01", "Carolay; asesoría legal", "Antes de usar datos reales", "Definir finalidad, base jurídica, conservación y atención de derechos."),
        ("LEG-02", "Franklin; OTI", "Antes de la emisión oficial", "Verificar firma institucional y recepción SGD cuando sean requisitos."),
    ]
    lineas = [r"\begin{longtable}{P{1.5cm} P{3.1cm} P{3.5cm} P{6.8cm}}",
              r"\caption{Acciones para los riesgos críticos.}\\",
              r"\toprule Riesgo & Responsable & Momento de revisión & Verificación\\\midrule\endfirsthead",
              r"\toprule Riesgo & Responsable & Momento de revisión & Verificación\\\midrule\endhead",
              r"\bottomrule\endfoot"]
    for fila in acciones:
        lineas.append(" & ".join(map(escapar, fila)) + r" \\ \addlinespace[5pt]")
    lineas += [r"\end{longtable}"]
    guardar("acciones_prioritarias.tex", "\n".join(lineas))
    for dim, archivo in [("Social", "impacto_social.tex"), ("Económico", "impacto_economico.tex"), ("Ambiental", "impacto_ambiental.tex")]:
        lineas = []
        for codigo, dimension, pregunta, respuesta, limite, refs in IMPACTOS:
            if dimension == dim:
                lineas += [
                    r"\noindent\textbf{" + escapar(codigo + ". " + pregunta) + r"}\par",
                    escapar(respuesta + " " + limite) + r"\par\medskip",
                ]
        guardar(archivo, "\n".join(lineas))
    lineas = [r"\begin{tabularx}{\textwidth}{P{3.8cm} Y P{3.8cm}}",
              r"\toprule Indicador & Medición & Frecuencia\\\midrule"]
    for id, dim, nombre, metodo, unidad, fuente, frecuencia, responsable in INDICADORES:
        if dim == "Ambiental":
            lineas.append(" & ".join(map(escapar, [nombre, metodo + " (" + unidad + ")", frecuencia])) + r" \\ \addlinespace[5pt]")
    lineas += [r"\bottomrule\end{tabularx}"]
    guardar("indicadores.tex", "\n".join(lineas))


if __name__ == "__main__":
    validar()
    IMG.mkdir(exist_ok=True)
    TEX.mkdir(exist_ok=True)
    figura()
    tablas()
    print("Mapa de riesgos ampliado y tablas actualizadas.")
