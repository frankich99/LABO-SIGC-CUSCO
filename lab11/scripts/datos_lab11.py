"""Fuente unica de datos verificados para Laboratorio 11: Burndown Chart (SIGC-CUSCO).

Centraliza todas las cifras, historias Jira (Proyecto SC), commits reales de
SIGC-CUSCO (16/11/2026 - 07/12/2026) y proyecciones para garantizar coherencia
exacta del 100% entre el libro Excel, las graficas Matplotlib y el informe LaTeX.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, timedelta


# ---------------------------------------------------------------------------
# Metadatos institucionales y del proyecto
# ---------------------------------------------------------------------------
META = {
    "universidad": "UNIVERSIDAD NACIONAL DE SAN ANTONIO ABAD DEL CUSCO",
    "facultad": "FACULTAD DE INGENIERÍA ELÉCTRICA, ELECTRÓNICA, INFORMÁTICA Y MECÁNICA",
    "escuela": "ESCUELA PROFESIONAL DE INGENIERÍA INFORMÁTICA Y DE SISTEMAS",
    "curso": "INGENIERÍA DE SOFTWARE I",
    "semestre": "2026-II",
    "laboratorio": "Laboratorio 11: Burndown Chart",
    "fecha_corte": "07 de diciembre de 2026",
    "fecha_corte_iso": "2026-12-07",
    "proyecto": "SIGC-CUSCO",
    "proyecto_nombre": "Sistema Integral de Gestión de Capacitaciones (SIGC-CUSCO)",
    "entidad": "Municipalidad Distrital de San Jerónimo (MDSJ)",
    "docente_teoria": "Prof. Jisbaj Gamarra Salas",
    "docente_practicas": "Ing. Lisha Sabah Diaz Caceres",
    "contraparte": "Lic. Adrian Valer (Director de OTI - MDSJ)",
    "jira_url": "https://unsaac-team-grupois.atlassian.net",
    "jira_proyecto": "SC",
    "jira_board_scrum": 136,
    "jira_board_kanban": 137,
    "repo_url": "https://github.com/frankich99/SIGC-CUSCO.git",
    "integrantes": [
        ("Choquenaira Quispe, Noe Franklin", "133962", "Líder Técnico / Scrum Master"),
        ("Yaranga Achahui, Aldo", "103179", "Desarrollador Backend / Offline"),
        ("Ccama Enriquez, Carolay", "210921", "Desarrolladora Fullstack / PDP"),
    ],
}

# ---------------------------------------------------------------------------
# Parte 2.1: Ejemplo base exacto de la Guia 11
# ---------------------------------------------------------------------------
EJEMPLO_GUIA_DATOS = [
    # (dia, puntos_restantes_real, linea_ideal_6pasos)
    (1, 30, 30),
    (2, 25, 25),
    (3, 20, 20),
]

EJEMPLO_GUIA_PROYECCION = [
    # Proyeccion lineal al ritmo observado de 5 SP/dia desde Dia 1 (30 SP)
    (1, 30, 30, "Dato guía"),
    (2, 25, 25, "Dato guía"),
    (3, 20, 20, "Dato guía"),
    (4, None, 15, "Proyección ideal"),
    (5, None, 10, "Proyección ideal"),
    (6, None, 5, "Proyección ideal"),
    (7, None, 0, "Cierre proyectado"),
]


# ---------------------------------------------------------------------------
# Parte 2.2: SC Sprint 6 (30/11/2026 - 11/12/2026, 10 dias habiles)
# Corte real verificado: Lunes 07/12/2026 (Dia 6 habil)
# ---------------------------------------------------------------------------
SPRINT6_INICIO = date(2026, 11, 30)
SPRINT6_DURACION = 10
SPRINT6_DIA_CORTE = 6
SPRINT6_UMBRAL_PCT = 0.20  # 20% del compromiso inicial (5.4 SP)


@dataclass(frozen=True)
class HistoriaSprint:
    clave: str
    historia: str
    resumen: str
    responsable: str
    sp_plan: int
    sp_final: int
    dia_cierre: int | None  # Dia habil (1..10) de cierre (real D1..D6, proy D7..D10)
    origen_cierre: str      # "Real (Git/Tests)" o "Proyectado"
    estado_corte: str       # Estado real verificado al 07/12/2026 (Dia 6)
    evidencia: str


BACKLOG_SPRINT6: list[HistoriaSprint] = [
    HistoriaSprint(
        clave="SC-26",
        historia="HU-12",
        resumen="Consulta de horarios, modalidades y detección de cruce docente (/horarios)",
        responsable="Choquenaira, Noe Franklin",
        sp_plan=3,
        sp_final=3,
        dia_cierre=1,
        origen_cierre="Real (Git/Tests)",
        estado_corte="Listo (ramaFRANKI)",
        evidencia="Lab 10 TDD + 3e996df: CourseScheduleService, schedules/Index.vue, 14 pruebas",
    ),
    HistoriaSprint(
        clave="SC-18",
        historia="HU-13",
        resumen="Seguridad de acceso: login con DNI, 2FA TOTP, rate limit y suite Auth",
        responsable="Ccama, Carolay",
        sp_plan=3,
        sp_final=3,
        dia_cierre=1,
        origen_cierre="Real (Git/Tests)",
        estado_corte="Listo (ramaFRANKI)",
        evidencia="Lab 10 + 3e996df: AuthenticationTest, TwoFactorChallengeTest, Fortify",
    ),
    HistoriaSprint(
        clave="SC-13",
        historia="HU-10",
        resumen="Gestión de usuarios, roles RBAC y Policies SOLID (arrastrada de Sprint 5)",
        responsable="Ccama, Carolay",
        sp_plan=5,
        sp_final=5,
        dia_cierre=2,
        origen_cierre="Real (Git/Tests)",
        estado_corte="Listo (ramaFRANKI)",
        evidencia="3e996df: UserPolicy, CoursePolicy, EnrollmentPolicy, UserRoleManagementTest",
    ),
    HistoriaSprint(
        clave="SC-34",
        historia="HU-05.1",
        resumen="Regla única de evaluación académica (umbral 0-100%, nota >= 11 y actas)",
        responsable="Choquenaira, Noe Franklin",
        sp_plan=3,
        sp_final=3,
        dia_cierre=2,
        origen_cierre="Real (Git/Tests)",
        estado_corte="Listo (ramaFRANKI)",
        evidencia="3e996df: AcademicEvaluationService, CourseActaController, 8 pruebas unit.",
    ),
    HistoriaSprint(
        clave="SC-23",
        historia="HU-08",
        resumen="Portal público de verificación con QR SVG permanente (?sig= sin DNI)",
        responsable="Yaranga, Aldo",
        sp_plan=3,
        sp_final=3,
        dia_cierre=2,
        origen_cierre="Real (Git/Tests)",
        estado_corte="Listo (ramaFRANKI)",
        evidencia="3e996df: QrSvgGenerator, CertificateVerificationController, PublicPortalTest",
    ),
    HistoriaSprint(
        clave="SC-35",
        historia="HU-05.2",
        resumen="Personalización de diplomas (Diplomado, Corporativo, Vanguardia + QR real)",
        responsable="Choquenaira, Noe Franklin",
        sp_plan=5,
        sp_final=5,
        dia_cierre=3,
        origen_cierre="Real (Git/Tests)",
        estado_corte="Listo (ramaFRANKI)",
        evidencia="c1d7c2a: CertificateSheetView.vue, CourseCertificateConfigService, 7 pruebas",
    ),
    HistoriaSprint(
        clave="SC-44",
        historia="Spike",
        resumen="Resiliencia API RENIEC/PeruDevs (fallback complete->simple, timeout y LSP)",
        responsable="Yaranga, Aldo",
        sp_plan=5,
        sp_final=5,
        dia_cierre=8,
        origen_cierre="Proyectado",
        estado_corte="En revisión (WIP local)",
        evidencia="Diff local 02/12 sin commit: PeruDevsDniService, DniLookupServiceTest (LSP)",
    ),
    HistoriaSprint(
        clave="SC-16",
        historia="HU-06",
        resumen="Unificación DRY de formularios de cursos (CourseForm.vue y código secuencial)",
        responsable="Choquenaira, Noe Franklin",
        sp_plan=0,
        sp_final=5,
        dia_cierre=9,
        origen_cierre="Proyectado",
        estado_corte="En revisión (WIP local)",
        evidencia="Cambio de alcance Día 3 (+5 SP): CourseForm.vue (-1,651 LOC), pendiente fix",
    ),
]


def _fecha_habil(inicio: date, dia_sprint: int) -> date:
    """Replica exactamente WORKDAY(inicio, dia-1) para dia >= 1 y inicio para dia == 0."""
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


# Cambios de alcance por dia (0..10) y eventos diarios
CAMBIOS_ALCANCE_SPRINT6: dict[int, int] = {
    3: 5,  # Incorporacion de SC-16 (unificacion DRY CourseForm.vue) el 02/12/2026
}

EVENTOS_DIARIOS_SPRINT6: dict[int, tuple[str, str]] = {
    0: ("Real (Planning)", "Sprint Planning: compromiso inicial 27 SP (<= 28 SP recomendado en Lab 08); arranca con SC-13 y SC-44."),
    1: ("Real (Git/Lab 10)", "Ciclo TDD completado: cierran SC-26 (3 SP) y SC-18 (3 SP); 184 Pest + 55 Vitest aprobados."),
    2: ("Real (Git 3e996df)", "Refactor SOLID masivo (136 archivos): cierran SC-13 (5), SC-34 (3) y SC-23 (3). Ventaja máxima (-11.6 SP)."),
    3: ("Real (Git c1d7c2a)", "Cierra SC-35 (5 SP, diplomas); ingresa SC-16 (+5 SP, DRY CourseForm.vue) -> meseta en 10 SP. 221 Pest / 71 Vitest."),
    4: ("Real (Git)", "Sin nuevos commits: 27 archivos de SC-44 y SC-16 quedan en working tree local de ramaFRANKI (Día 1 meseta)."),
    5: ("Real (Git)", "Continúa meseta de integración sin PR hacia main; la holgura respecto a la ideal baja de -6.2 a -3.5 SP."),
    6: ("Real (Corte 07/12)", "Auditoría en vivo en puerto 8000 (0 errores 5xx, PHPStan N7 OK); se detectan fixes DoD antes de PR a main."),
    7: ("Proyectado", "Feriado 08/12 (sin cierres): la curva real cruza sobre la ideal (+1.9 SP -> estado Atrasado)."),
    8: ("Proyectado", "Commit y cierre de SC-44 (5 SP, resiliencia DNI + pruebas LSP); equipo retorna a ritmo (-0.4 SP)."),
    9: ("Proyectado", "Fix instructor_id en CourseForm.vue, cierre de SC-16 (5 SP) y merge PR ramaFRANKI -> main."),
    10: ("Proyectado", "Cierre de Sprint 6: verificación CI (Pest + Vitest), actualización Jira Board 136 y Sprint Review."),
}


def calcular_tabla_burndown_sprint6() -> list[dict]:
    """Calcula la serie diaria completa (Dias 0..10) de SC Sprint 6."""
    compromiso = sum(h.sp_plan for h in BACKLOG_SPRINT6)
    umbral_sp = round(compromiso * SPRINT6_UMBRAL_PCT, 2)
    filas: list[dict] = []
    alcance_acum = compromiso

    for dia in range(0, SPRINT6_DURACION + 1):
        cambio = CAMBIOS_ALCANCE_SPRINT6.get(dia, 0)
        alcance_acum += cambio
        terminados = sum(
            h.sp_final
            for h in BACKLOG_SPRINT6
            if h.dia_cierre is not None and h.dia_cierre <= dia
        )
        restantes = alcance_acum - terminados
        ideal = round(compromiso * (1.0 - dia / SPRINT6_DURACION), 2)
        desviacion = round(restantes - ideal, 2)

        if desviacion > umbral_sp:
            semaforo = "Crítico"
        elif desviacion > 0:
            semaforo = "Atrasado"
        elif desviacion < -2.0:
            semaforo = "Adelantado"
        else:
            semaforo = "En ritmo"

        fuente, evento = EVENTOS_DIARIOS_SPRINT6[dia]
        filas.append(
            {
                "dia": dia,
                "fecha": _fecha_habil(SPRINT6_INICIO, dia),
                "cambio_alcance": cambio,
                "alcance_acum": alcance_acum,
                "terminados_acum": terminados,
                "restantes_real": restantes,
                "ideal": ideal,
                "desviacion": desviacion,
                "semaforo": semaforo,
                "fuente": fuente,
                "evento": evento,
            }
        )
    return filas


# ---------------------------------------------------------------------------
# Historico Multi-Sprint (Sprints 4, 5 y 6) y Desglose Real de Sprint 5 en main
# ---------------------------------------------------------------------------
HISTORICO_SPRINTS = [
    {
        "sprint": "SC Sprint 4",
        "periodo": "26/10 - 09/11/2026",
        "fuente": "Jira real (corte 16/11)",
        "comprometido": 86,
        "alcance_final": 86,
        "velocidad": 8,
        "tipo": "Real (Jira)",
        "observacion": "Solo SC-19 cerrada en Jira; 39 SP duplicados por padres divididos y tablero sin actualizar.",
    },
    {
        "sprint": "SC Sprint 5 (Sim. Lab 08)",
        "periodo": "16/11 - 27/11/2026",
        "fuente": "Escenario simulado Lab 08",
        "comprometido": 30,
        "alcance_final": 33,
        "velocidad": 28,
        "tipo": "Simulado (Ref.)",
        "observacion": "Proyección académica del 16/11 (+3 SP en SC-35; SC-13 pendiente). No cuenta como velocidad real.",
    },
    {
        "sprint": "SC Sprint 5 (Real main)",
        "periodo": "16/11 - 27/11/2026",
        "fuente": "Git real main (PR #3 y #4)",
        "comprometido": 30,
        "alcance_final": 48,
        "velocidad": 31,
        "tipo": "Real (Git main)",
        "observacion": "Integró SC-31..33 (13 SP) + épica offline SC-37..40 (18 SP) entre 16-18/11; 17 SP movidos a Sprint 6.",
    },
    {
        "sprint": "SC Sprint 6 (Corte Día 6)",
        "periodo": "30/11 - 07/12/2026",
        "fuente": "Real ramaFRANKI + Tests",
        "comprometido": 27,
        "alcance_final": 32,
        "velocidad": 22,
        "tipo": "Real (En curso)",
        "observacion": "6/8 historias verificadas con 221 Pest y 71 Vitest; 10 SP en working tree y PR a main pendiente.",
    },
    {
        "sprint": "SC Sprint 6 (Proyección)",
        "periodo": "30/11 - 11/12/2026",
        "fuente": "Proyección cierre Día 10",
        "comprometido": 27,
        "alcance_final": 32,
        "velocidad": 32,
        "tipo": "Proyectado",
        "observacion": "Cierre de SC-44 (Día 8) y SC-16 + merge a main (Día 9) tras corregir 2 hallazgos de auditoría.",
    },
]

SPRINT5_REAL_MAIN_HISTORIAS = [
    ("SC-31", "HU-03.1", "QR dinámico con renovación de 5 minutos por sesión", "Yaranga, Aldo", 5, "18/11/2026", "PR #3 (a8d3519)"),
    ("SC-32", "HU-03.2", "Kiosco DNI entrada/salida y permanencia >= 80%", "Yaranga, Aldo", 5, "18/11/2026", "PR #3 (a8d3519)"),
    ("SC-33", "HU-03.3", "Lista en vivo de sesión sin marcaciones duplicadas", "Yaranga, Aldo", 3, "18/11/2026", "PR #3 (a8d3519)"),
    ("SC-37", "HU-11.1", "Spike almacenamiento offline (idb vs Dexie) + ADR 0001", "Yaranga, Aldo", 2, "18/11/2026", "PR #4 (29e4a04)"),
    ("SC-38", "HU-11.2", "Detección offline, timeout 8s y cola IndexedDB local", "Yaranga, Aldo", 5, "18/11/2026", "PR #4 (29e4a04)"),
    ("SC-39", "HU-11.3", "Sync por lotes (<=50) idempotente con client_uuid", "Yaranga, Aldo", 8, "18/11/2026", "PR #4 (29e4a04)"),
    ("SC-40", "HU-11.4", "Indicador de pendientes y almacén rejected (IDB v2)", "Yaranga, Aldo", 3, "18/11/2026", "PR #4 (29e4a04)"),
]


# ---------------------------------------------------------------------------
# Metricas verificadas de calidad tecnica de SIGC-CUSCO al 07/12/2026
# ---------------------------------------------------------------------------
METRICAS_CALIDAD_SIGC = {
    "php_lint_archivos": 151,
    "phpstan_nivel": 7,
    "pest_archivos": 30,
    "pest_casos": 221,
    "pest_aserciones": 1012,
    "vitest_archivos": 12,
    "vitest_casos": 71,
    "tests_totales": 292,
    "migraciones_ok": 15,
    "rutas_totales": 96,
    "cursos_vivos_bd": 7,
    "inscripciones_vivas_bd": 16,
    "errores_5xx_puerto8000": 0,
    "archivos_wip_sin_commit": 27,
}


def validar() -> dict:
    """Ejecuta comprobaciones aritmeticas estrictas sobre toda la base de datos."""
    compromiso = sum(h.sp_plan for h in BACKLOG_SPRINT6)
    alcance_final = sum(h.sp_final for h in BACKLOG_SPRINT6)
    assert compromiso == 27, f"Compromiso esperado 27, obtenido {compromiso}"
    assert alcance_final == 32, f"Alcance final esperado 32, obtenido {alcance_final}"
    assert sum(CAMBIOS_ALCANCE_SPRINT6.values()) == alcance_final - compromiso

    filas = calcular_tabla_burndown_sprint6()
    assert len(filas) == 11
    assert filas[0]["restantes_real"] == 27 and filas[0]["ideal"] == 27.0
    assert filas[6]["fecha"] == date(2026, 12, 7), f"Dia 6 debe ser 2026-12-07, dio {filas[6]['fecha']}"
    assert filas[6]["terminados_acum"] == 22
    assert filas[6]["restantes_real"] == 10
    assert filas[6]["ideal"] == 10.8
    assert filas[6]["desviacion"] == -0.8
    assert filas[7]["desviacion"] == 1.9 and filas[7]["semaforo"] == "Atrasado"
    assert filas[10]["restantes_real"] == 0 and filas[10]["ideal"] == 0.0

    sp5_real = sum(item[4] for item in SPRINT5_REAL_MAIN_HISTORIAS)
    assert sp5_real == 31, f"Sprint 5 real main debe sumar 31 SP, dio {sp5_real}"

    assert METRICAS_CALIDAD_SIGC["pest_casos"] + METRICAS_CALIDAD_SIGC["vitest_casos"] == 292

    return {
        "compromiso_sprint6": compromiso,
        "alcance_final_sprint6": alcance_final,
        "cerrados_corte_dia6": filas[6]["terminados_acum"],
        "restantes_corte_dia6": filas[6]["restantes_real"],
        "desviacion_corte_dia6": filas[6]["desviacion"],
        "velocidad_sprint5_real_main": sp5_real,
        "velocidad_media_real_3sprints": round((8 + 31 + 22) / 3, 2),
        "velocidad_media_real_s5_s6corte": round((31 + 22) / 2, 2),
    }


if __name__ == "__main__":
    resumen = validar()
    print("OK datos_lab11.py validado:", resumen)
