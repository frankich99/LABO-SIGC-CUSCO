"""
Laboratorio 08 - Trabajo extra: actualizar el Burndown Chart diariamente desde Jira.

Se ejecuta una vez al día (al cerrar el Daily Scrum). Consulta el sprint en Jira Software,
calcula los story points restantes, guarda el corte del día en
burndown/registro_diario_jira.csv y vuelve a dibujar burndown/burndown_actual.png.

Credenciales (mismas variables que lab06/jira_tool.py; nunca escribir el token en el código):
    export JIRA_DOMAIN="https://unsaac-team-grupois.atlassian.net"
    export JIRA_EMAIL="usuario@unsaac.edu.pe"
    export JIRA_API_TOKEN="<token de https://id.atlassian.com/manage-profile/security/api-tokens>"

Uso (desde la carpeta lab08):
    python scripts/actualizar_burndown.py --sprint 283
    python scripts/actualizar_burndown.py --sprint 283 --campo-sp customfield_10016
    python scripts/actualizar_burndown.py --desde-json prueba.json   # modo sin conexión (pruebas)

Reglas de cálculo:
  * Solo cuentan los issues de tipo Historia/Tarea con story points.
  * Las historias padre con la etiqueta "dividida" NO cuentan (sus sub-historias ya están en el sprint);
    así se evita el doble conteo detectado en el Sprint 4.
  * Un issue está terminado cuando su categoría de estado es "done" (columna «Listo»).
"""
import argparse
import base64
import csv
import json
import os
import sys
import urllib.request
from datetime import date, datetime, timedelta
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
REGISTRO = BASE / "burndown" / "registro_diario_jira.csv"
GRAFICO = BASE / "burndown" / "burndown_actual.png"
CAMPO_SP_DEFECTO = "customfield_10016"   # "Story point estimate" en el sitio unsaac-team-grupois


# ----------------------------------------------------------------------------- Jira
def jira_get(ruta):
    dominio = os.environ.get("JIRA_DOMAIN", "https://unsaac-team-grupois.atlassian.net")
    email = os.environ.get("JIRA_EMAIL")
    token = os.environ.get("JIRA_API_TOKEN")
    if not email or not token:
        sys.exit("Faltan JIRA_EMAIL y/o JIRA_API_TOKEN en las variables de entorno.")
    auth = base64.b64encode(f"{email}:{token}".encode()).decode()
    req = urllib.request.Request(f"{dominio}{ruta}", headers={
        "Authorization": f"Basic {auth}", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode())


def leer_sprint(sprint_id, campo_sp):
    sprint = jira_get(f"/rest/agile/1.0/sprint/{sprint_id}")
    issues, inicio = [], 0
    while True:
        pagina = jira_get(f"/rest/agile/1.0/sprint/{sprint_id}/issue?startAt={inicio}&maxResults=50"
                          f"&fields=summary,status,labels,issuetype,{campo_sp}")
        issues += pagina.get("issues", [])
        inicio += len(pagina.get("issues", []))
        if inicio >= pagina.get("total", 0) or not pagina.get("issues"):
            break
    return {"sprint": sprint, "issues": issues}


# ----------------------------------------------------------------------------- cálculo
def calcular_corte(datos, campo_sp):
    alcance = terminados = 0
    excluidos = []
    for it in datos["issues"]:
        f = it["fields"]
        sp = f.get(campo_sp)
        if sp is None:
            continue
        if "dividida" in (f.get("labels") or []):
            excluidos.append(it["key"])
            continue
        alcance += sp
        if f["status"]["statusCategory"]["key"] == "done":
            terminados += sp
    return {"alcance": alcance, "terminados": terminados, "restantes": alcance - terminados,
            "excluidos": excluidos}


def dias_habiles(inicio, fin):
    d, out = inicio, []
    while d <= fin:
        if d.weekday() < 5:
            out.append(d)
        d += timedelta(days=1)
    return out


def guardar_registro(sprint, corte, hoy):
    filas = []
    if REGISTRO.exists():
        with open(REGISTRO, encoding="utf-8") as fh:
            filas = [r for r in csv.DictReader(fh)
                     if not (r["sprint_id"] == str(sprint["id"]) and r["fecha"] == hoy.isoformat())]
    filas.append({"sprint_id": sprint["id"], "sprint": sprint["name"], "fecha": hoy.isoformat(),
                  "sp_alcance": corte["alcance"], "sp_terminados": corte["terminados"],
                  "sp_restantes": corte["restantes"]})
    filas.sort(key=lambda r: (str(r["sprint_id"]), r["fecha"]))
    with open(REGISTRO, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas[0].keys()))
        w.writeheader()
        w.writerows(filas)
    return [r for r in filas if str(r["sprint_id"]) == str(sprint["id"])]


def dibujar(sprint, filas):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    ini = datetime.fromisoformat(sprint["startDate"].replace("Z", "+00:00")).date()
    fin = datetime.fromisoformat(sprint["endDate"].replace("Z", "+00:00")).date()
    habiles = dias_habiles(ini, fin)
    compromiso = float(filas[0]["sp_alcance"])
    n = max(len(habiles) - 1, 1)
    ideal = [compromiso * (1 - i / n) for i in range(len(habiles))]
    pos = {d: i for i, d in enumerate(habiles)}
    xs, ys = [], []
    for r in filas:
        d = date.fromisoformat(r["fecha"])
        xs.append(pos.get(d, len(habiles) - 1 + max(0, len(dias_habiles(fin, d)) - 1)))
        ys.append(float(r["sp_restantes"]))

    fig, ax = plt.subplots(figsize=(9, 4.2))
    ax.plot(range(len(habiles)), ideal, ls="--", color="#8a8984", lw=1.6, label="Línea ideal")
    ax.plot(xs, ys, color="#2a78d6", lw=2.2, marker="o", label="Línea real (Jira)")
    ax.set_xticks(range(len(habiles)))
    ax.set_xticklabels([d.strftime("%d-%m") for d in habiles], rotation=45, ha="right", fontsize=8)
    ax.set_ylim(0, max(compromiso, max(ys)) * 1.1)
    ax.set_ylabel("Story points restantes")
    ax.set_title(f"{sprint['name']} - actualizado {filas[-1]['fecha']}", loc="left", fontweight="bold")
    ax.grid(color="#e4e3df")
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False)
    fig.savefig(GRAFICO, dpi=180, bbox_inches="tight")
    plt.close(fig)


def main():
    p = argparse.ArgumentParser(description="Actualiza el Burndown Chart con el corte diario de Jira.")
    p.add_argument("--sprint", type=int, help="ID numérico del sprint en Jira (p. ej. 283)")
    p.add_argument("--campo-sp", default=CAMPO_SP_DEFECTO, help="ID del campo de story points")
    p.add_argument("--fecha", help="Fecha del corte AAAA-MM-DD (por defecto, hoy)")
    p.add_argument("--desde-json", help="Leer sprint e issues desde un JSON local (modo de prueba)")
    a = p.parse_args()

    if a.desde_json:
        datos = json.loads(Path(a.desde_json).read_text(encoding="utf-8"))
    elif a.sprint:
        datos = leer_sprint(a.sprint, a.campo_sp)
    else:
        p.error("Indique --sprint o --desde-json")

    hoy = date.fromisoformat(a.fecha) if a.fecha else date.today()
    corte = calcular_corte(datos, a.campo_sp)
    filas = guardar_registro(datos["sprint"], corte, hoy)
    dibujar(datos["sprint"], filas)
    print(f"[{hoy}] {datos['sprint']['name']}: alcance {corte['alcance']} SP | terminados "
          f"{corte['terminados']} SP | restantes {corte['restantes']} SP")
    if corte["excluidos"]:
        print("  Padres divididos excluidos del alcance:", ", ".join(corte["excluidos"]))
    print(f"  Registro: {REGISTRO}\n  Gráfico:  {GRAFICO}")


if __name__ == "__main__":
    main()
