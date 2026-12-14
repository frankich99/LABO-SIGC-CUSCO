# SIGC-CUSCO: Sistema Integral de Gestión de Capacitaciones

[![Repositorio](https://img.shields.io/badge/GitHub-SIGC--CUSCO-blue.svg)](https://github.com/frankich99/SIGC-CUSCO)
[![Universidad](https://img.shields.io/badge/UNSAAC-Ingeniería_Informática_y_de_Sistemas-red.svg)](https://www.unsaac.edu.pe/)
[![Curso](https://img.shields.io/badge/Curso-Ingeniería_de_Software_I-orange.svg)](https://www.unsaac.edu.pe/)
[![Documentación Lab 03](https://img.shields.io/badge/LaTeX-Lab_03_PDF-brightgreen.svg)](lab03/docs/latex/main.pdf)
[![Documentación Lab 04](https://img.shields.io/badge/LaTeX-Lab_04_PDF-purple.svg)](lab04/Lab_04_Informe_SIGC_CUSCO.pdf)
[![Documentación Lab 05](https://img.shields.io/badge/LaTeX-Lab_05_PDF-blue.svg)](lab05/Lab_05_Informe_SIGC_CUSCO.pdf)
[![Documentación Lab 06](https://img.shields.io/badge/LaTeX-Lab_06_PDF-red.svg)](lab06/INFORME_LABORATORIO_06.pdf)
[![Documentación Lab 08](https://img.shields.io/badge/LaTeX-Lab_08_PDF-teal.svg)](lab08/INFORME_LABORATORIO_08.pdf)
[![Documentación Lab 12](https://img.shields.io/badge/LaTeX-Lab_12_PDF-darkgreen.svg)](lab12/INFORME_LABORATORIO_12.pdf)

---

## 📌 Descripción del Proyecto

**SIGC-CUSCO** es una plataforma web integral diseñada para centralizar, automatizar y auditar el ciclo completo de capacitación en instituciones públicas (como municipalidades de la región Cusco) y empresas privadas (con foco especial en el sector turismo: hoteles, agencias y restaurantes).

El sistema sustituye el uso desarticulado de hojas de cálculo de Excel, listas físicas de asistencia y diplomas manuales en Word o Canva, garantizando **trazabilidad completa desde la convocatoria e inscripción digital con DNI hasta la emisión masiva de certificados PDF respaldados con código QR y verificación pública**.

---

## 👥 Datos Académicos y Equipo de Trabajo

* **Institución:** Universidad Nacional de San Antonio Abad del Cusco (UNSAAC)
* **Facultad:** Facultad de Ingeniería Eléctrica, Electrónica, Informática y Mecánica
* **Escuela Profesional:** Ingeniería Informática y de Sistemas
* **Asignatura:** Ingeniería de Software I
* **Docente:** Ing. Lisha Sabah Diaz Caceres

### Integrantes:
* **Choquenaira Quispe, Noe Franklin** — 133962 — [GitHub: @frankich99](https://github.com/frankich99)
* **Yaranga Achahui, Aldo** — 103179
* **Ccama Enriquez, Carolay** — 210921

---

## 🚀 Contenido del Laboratorio 02 (Agile Inception)

1. **Identificación y Matriz de Stakeholders:** Caracterización de Municipalidades (OSCE/SIGA), Empresas Turísticas (Atención al cliente), Participantes, Capacitadores y Administradores TI.
2. **Definición de la Visión (Geoffrey Moore):** Declaración canónica, matriz de alcance (*Es / No Es / Hace / No Hace*) y objetivos SMART.
3. **Lean Canvas Refinado (9 Bloques):** Modelado ágil de negocio en orientación horizontal ajustado a una sola página (`docs/latex/secciones/04_lean_canvas.tex`).
4. **Matriz de Riesgos Iniciales:** Mitigación técnica para brecha digital, conectividad *Offline-First* y autenticidad documental (hash SHA-256 + QR público).
5. **Arquitectura y Flujo del Sistema:** 8 módulos funcionales, diccionario de datos y flujo operativo.
6. **Gestión Ágil con Jira Software:** Configuración del proyecto de desarrollo con políticas de flujo (Backlog, To Do, In Progress, QA, Done).
7. **Reflexión sobre Control de Versiones con Git:** Sustento de desarrollo colaborativo concurrente, trazabilidad y prevención de fallos.
8. **Trabajo Extra (Benchmarking de Mercado):** Comparativa frente a Moodle, Google Workspace, LMS corporativos (Crehana/Platzi) y portales estatales (OSCE).

---

## 📋 Contenido del Laboratorio 03 (Historias de Usuario y Product Backlog)

1. **Parte 1 — Identificación de Funcionalidades:** Mapeo de 12 requerimientos funcionales aterrizados al SIGC-CUSCO (autenticación RBAC, cursos, inscripción con DNI, control de asistencia QR, evaluaciones, certificados PDF y verificación pública).
2. **Parte 2 — Historias de Usuario:** Redacción de historias en formato estándar (*Como [usuario], quiero [funcionalidad], para [beneficio]*) cubriendo los roles del sistema (Participante, Docente, Administrador, Gerente Municipal y Ciudadano).
3. **Parte 3 — Product Backlog Priorizado (Jira Software):** Ordenamiento ágil aplicando la técnica MoSCoW (*Must Have, Should Have, Could Have*) y estructuración en Jira (`lab03/docs/jira/SIGC-CUSCO-jira.md`).
4. **Archivo de Importación Automática para Jira:** Archivo `.csv` estructurado listo para carga masiva (`lab03/docs/jira/jira_import_sigc_cusco.csv`).
5. **Trabajo Extra — Criterios de Aceptación:** Definición de escenarios de validación bajo el formato BDD (*Dado / Cuando / Entonces*) para las historias prioritarias.

---

## 🎨 Contenido del Laboratorio 04 (Modelado del Sistema: UML y Prototipos)

1. **Parte 1 — Diagrama de Casos de Uso (UML):**
   * Modelado completo de fronteras del sistema, actores principales (*Participante*, *Docente*, *Administrador*, *Sistema Central/RENIEC*) y 11 casos de uso centrales con relaciones `<<include>>` y `<<extend>>`.
   * Formato editable nativo en **Draw.io**: [`lab04/diagramas/casos_de_uso.drawio`](lab04/diagramas/casos_de_uso.drawio).
2. **Parte 2 — Diagrama de Clases (UML):**
   * Modelo del dominio tipado con atributos, métodos de negocio, visibilidad y multiplicidades (`User`, `Course`, `Enrollment`, `AttendanceRecord`, `CertificateService`, `UserRole`, `CourseStatus`).
   * Formato editable nativo en **Draw.io**: [`lab04/diagramas/clases.drawio`](lab04/diagramas/clases.drawio).
3. **Parte 3 — Prototipos y Capturas del Sistema en Ejecución:**
   * **Login:** Prototipo interactivo y captura real del login en Laravel 13 e Inertia Vue 3 (`localhost:8000/login`).
   * **Alertas:** Centro de notificaciones con códigos de urgencia (cierre de actas, inasistencia crítica al 25% y diplomas emitidos).
   * **Reportes:** Dashboard analítico e interfaz de validación pública de diplomas con código, nota y hash SHA-256 verificado (`localhost:8000/certificates`).
4. **Trabajo Extra — Experiencia de Usuario (UX) y Validación con Usuarios:**
   * Aplicación de heurísticas de usabilidad de Jakob Nielsen en el software real.
   * Evidencias de interfaces reales: Dashboard autenticado, portal de convocatorias y ficha de curso con control de vacantes en tiempo real.
   * Protocolo de evaluación con usuarios representativos y consolidación en la escala **SUS (System Usability Scale: 86.5/100 - Grado A)**.
5. **Informe Técnico Final en LaTeX:**
   * Código fuente modular en [`lab04/latex/`](lab04/latex/).
   * Documento compilado con formato sobrio oficial de la UNSAAC: [`lab04/Lab_04_Informe_SIGC_CUSCO.pdf`](lab04/Lab_04_Informe_SIGC_CUSCO.pdf).

---

## 🃏 Contenido del Laboratorio 05 (Estimación de Esfuerzo con Planning Poker)

1. **Parte 1 — Preparación del Product Backlog:**
   * Auditoría y homologación de las historias de usuario de Lab 03 con el gestor de proyectos Jira Software (`SC-13` a `SC-27`).
   * Adición formal de la historia de autenticación (`HU-13 / SC-18`) para completar el flujo base (13 historias a estimar).
   * Definición de la historia de referencia (*Golden Story*): `HU-12` (Consultar catálogo público) = 3 SP.
2. **Parte 2 — Sesión de Planning Poker:**
   * Estimación relativa colaborativa con los tres integrantes del equipo mediante baraja con escala modificada de Fibonacci (1, 2, 3, 5, 8, 13, 21).
   * Debate y resolución de discrepancias en historias con mayor dispersión (`HU-03` QR dinámico, `HU-07` multientidad, `HU-11` sincronización offline).
   * Registro estructurado de votos por ronda en [`lab05/backlog/sesion_planning_poker.json`](lab05/backlog/sesion_planning_poker.json).
3. **Parte 3 — Registro en Jira y Clasificación del Backlog:**
   * Carga de Story Points consensuados en Jira Software y asignación de etiquetas (`sp-corta`, `sp-media`, `sp-compleja`, `lab05`).
   * Clasificación del backlog (99 SP iniciales): 4 Cortas (11 SP), 5 Medias (28 SP) y 4 Complejas (60 SP).
   * Exportación tabular formal en [`lab05/backlog/product_backlog_estimado.csv`](lab05/backlog/product_backlog_estimado.csv).
4. **Trabajo Extra — Refinamiento y Descomposición de Historias Grandes:**
   * Desglose sistemático de las 4 historias de 13+ SP en 13 historias atómicas bajo principios INVEST y técnicas de ingeniería (Spike técnico, división por fases y reglas de negocio).
   * Consolidación del Product Backlog activo ejecutable: **22 historias de usuario con 96 Story Points** (ninguna historia excede los 8 SP).
   * Registro estructurado en [`lab05/backlog/backlog_refinado.csv`](lab05/backlog/backlog_refinado.csv).
5. **Informe Técnico Final en LaTeX:**
   * Código fuente modular en [`lab05/latex/`](lab05/latex/).
   * Documento compilado con formato oficial de la UNSAAC: [`lab05/Lab_05_Informe_SIGC_CUSCO.pdf`](lab05/Lab_05_Informe_SIGC_CUSCO.pdf).

---

## 📂 Estructura General del Repositorio

```text
LABO-SIGC-CUSCO/
├── README.md                          # Presentación oficial del repositorio y los laboratorios
│
├── lab12/                             # Laboratorio 12: Refactorización y Buenas Prácticas (Clean Code)
│   ├── INFORME_LABORATORIO_12.pdf     # Informe técnico oficial compilado (17 páginas, 0 warnings)
│   ├── Lab 12 ING. DE SOFTWARE.pdf    # Guía oficial del laboratorio
│   ├── codigo/                        # Código real Antes (HEAD c1d7c2ad) vs. Después (PAR-01..PAR-08)
│   ├── herramientas/                  # ESLint v9 Flat Config y sonar-project.properties
│   ├── evidencias/                    # Salidas verificadas de ESLint, Pest, Vitest, Pint y PHPStan N7
│   ├── img/                           # Capturas Antes/Después y panel comparativo SonarQube (400 DPI)
│   ├── scripts/                       # Auditoría AST/CPD, gráficos, compilación y verificación QA
│   └── latex/                         # Código fuente modular del informe en LaTeX
│
├── lab08/                             # Laboratorio 08: Burndown Chart
│   ├── INFORME_LABORATORIO_08.pdf     # Informe técnico oficial compilado (PDF)
│   ├── Lab 8 ING. DE SOFTWARE.pdf     # Guía oficial del laboratorio
│   ├── burndown/                      # Datos (Jira real + Sprint 5) y libro de Excel
│   ├── scripts/                       # Gráficos, Excel y actualización diaria desde Jira
│   └── latex/                         # Código fuente modular del informe
│
├── lab05/                             # Laboratorio 05: Estimación con Planning Poker
│   ├── Lab_05_Informe_SIGC_CUSCO.pdf  # Informe técnico oficial compilado (PDF)
│   ├── Lab 5 ING. DE SOFTWARE.pdf     # Guía oficial del laboratorio
│   ├── backlog/                       # Datos estructurados del backlog y sesión de poker
│   │   ├── sesion_planning_poker.json # Registro de votos por ronda de cada integrante
│   │   ├── product_backlog_estimado.csv # Backlog estimado (13 historias, 99 SP)
│   │   └── backlog_refinado.csv       # Backlog refinado atómico (22 historias, 96 SP)
│   └── latex/                         # Código fuente modular en LaTeX
│       ├── main.tex                   # Documento principal LaTeX
│       ├── main.pdf                   # PDF compilado en carpeta LaTeX
│       ├── config/packages.tex        # Configuración formal institucional
│       ├── secciones/                 # Portada, Dinámica, Jira, Refinamiento, Conclusiones
│       └── imagenes/                  # Evidencias de sesión, Jira y clasificación
│
├── lab04/                             # Laboratorio 04: Modelado UML y Prototipos
│   ├── Lab_04_Informe_SIGC_CUSCO.pdf  # Informe técnico oficial compilado (PDF)
│   ├── diagramas/                     # Modelos nativos editables en Draw.io y PlantUML
│   │   ├── casos_de_uso.drawio        # Diagrama de Casos de Uso editable
│   │   ├── clases.drawio              # Diagrama de Clases editable
│   │   ├── casos_de_uso.puml          # Código fuente PlantUML
│   │   └── clases.puml                # Código fuente PlantUML
│   └── latex/                         # Código fuente modular en LaTeX
│       ├── main.tex                   # Documento principal LaTeX
│       ├── config/packages.tex        # Configuración formal institucional
│       ├── secciones/                 # Portada, Casos de Uso, Clases, Prototipos, UX
│       └── imagenes/                  # Capturas reales del sistema en localhost y diagramas
│
├── lab03/                             # Laboratorio 03: Elicitación de Requerimientos
│   ├── Lab 3 ING. DE SOFTWARE.pdf     # Guía oficial del laboratorio
│   ├── jira_import_sigc_cusco.csv     # Plantilla CSV para importación masiva en Jira
│   └── docs/
│       ├── latex/                     # Informe técnico modular en LaTeX
│       │   ├── main.tex               # Documento principal
│       │   ├── main.pdf               # Documento PDF compilado
│       │   └── secciones/             # Secciones del Lab 03
│       └── jira/                      # Backlog e historias en Jira
│
└── docs/                              # Documentación del Laboratorio 02 (Agile Inception)
    ├── latex/                         # Fuente LaTeX del Lab 02
    └── v2/                            # Especificación técnica v2
```

---

## 🛠️ Compilación de Documentos LaTeX

Para compilar el informe técnico del **Laboratorio 05**:

```bash
# Navegar al directorio de LaTeX del Lab 05
cd lab05/latex

# Compilar con pdflatex (dos pasadas para actualizar tabla de contenidos y referencias cruzadas)
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
```

Para compilar el informe técnico del **Laboratorio 04**:

```bash
# Navegar al directorio de LaTeX del Lab 04
cd lab04/latex

# Compilar con pdflatex
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
```

---


---

## 📊 Contenido del Laboratorio 06 (Gestión del Flujo de Trabajo con Kanban)

1. **Parte 1 — Diseño del Tablero Kanban:**
   * Configuración del flujo continuo sobre Jira Software Cloud enlazado al proyecto SIGC-CUSCO y la Municipalidad Distrital de San Jerónimo (MDSJ).
   * Definición de 5 columnas normalizadas: *Backlog*, *Por hacer* (10155), *En progreso / En curso* (10156), *En revisión* (10158) y *Terminado / Listo* (10157).
   * Enlace directo al tablero activo en Jira: [Jira Software - Tablero Kanban SC](https://unsaac-team-grupois.atlassian.net/jira/software/projects/SC/boards/136).
2. **Parte 2 — Configuración del Flujo y Límites WIP:**
   * Asignación del inventario de 41 incidencias priorizadas con liderazgo de Noe Franklin Choquenaira Quispe (52% de carga técnica), Aldo Yaranga Achahui (26%) y Carolay Ccama Enriquez (22%).
   * Fijación matemática de límites de trabajo en progreso: **WIP = 3** en *En progreso* (1 tarea activa por desarrollador) y **WIP = 2** en *En revisión* para evitar el costo de cambio de contexto (*multitasking penalty*).
3. **Parte 3 — Simulación de Flujo y Cuellos de Botella:**
   * Movimiento dinámico de tareas según avance y saturación forzada de la columna *En revisión* (4 tareas simultáneas, duplicando el límite WIP = 2).
   * Diagnóstico del efecto de bloqueo (*Backpressure*) y resolución inmediata mediante la técnica colaborativa de *Swarming* (*Stop Starting, Start Finishing*).
4. **Entregables y Vinculación con la Municipalidad de San Jerónimo (MDSJ):**
   * Formalización del acta de reunión del 20 de octubre de 2026 con el Director de OTI de San Jerónimo, Lic. Adrian Valer (módulos de PDP anual, asistencia con lector de DNI en auditorio, certificados con firma digital y pasarela RENIEC).
   * Análisis de métricas: Diagrama de Flujo Acumulado (CFD), tiempos de ciclo (promedio 2.10 días), tiempo de entrega (promedio 5.02 días) y comprobación empírica de la Ley de Little (Cycle Time = WIP / Throughput).
   * Evidencias de software ejecutables en el repositorio real (SIGC-CUSCO).
5. **Trabajo Extra — Mantenimiento Continuo del Tablero:**
   * Protocolo de actualización semanal: Daily Standup de 10 min, principio estricto de jalado (*Pull*) y auditoría semanal del CFD.
6. **Informe Técnico Final en LaTeX:**
   * Código fuente modular en [lab06/latex/](lab06/latex/).
   * Documento compilado con formato oficial de la UNSAAC: [lab06/INFORME_LABORATORIO_06.pdf](lab06/INFORME_LABORATORIO_06.pdf).

---

## 📉 Contenido del Laboratorio 08 (Burndown Chart y Métricas Ágiles)

1. **Fundamento y Parte 1 — Introducción al Burndown:**
   * Qué mide (story points pendientes por día del sprint) y cómo se interpreta: línea ideal `I(d) = C·(1 − d/N)`, línea real `R(d) = C + ΔA(d) − T(d)` y desviación `D(d) = R(d) − I(d)`.
   * Guía visual de los cuatro patrones típicos (en ritmo, atrasado, adelantado, bloqueo/aumento de alcance) con la acción que corresponde a cada uno.
2. **Parte 2 — Construcción del gráfico:**
   * Ejemplo de la guía (30 → 25 → 20 SP): ritmo de 5 SP/día, terminaría el Día 7.
   * **Datos reales de Jira (SC Sprint 4, sprint 283):** 23 issues; Jira suma 125 SP, pero **39 SP están duplicados** por historias padre ya divididas (`SC-14`, `SC-20`, `SC-22`). Alcance real: 86 SP, con solo 8 SP en *Listo*, así que el burndown sale plano en 78 SP.
   * **SC Sprint 5 replanificado (16-nov al 27-nov):** 7 historias y 30 SP, sin padres duplicados y priorizando lo que ya estaba *En curso*. El Día 0 es dato real de Jira; los Días 1–10 son un **escenario simulado** para el laboratorio.
   * Libro de Excel con fórmulas (`SUMIFS`, línea ideal, desviación, semáforo) y gráficos nativos: [`lab08/burndown/Burndown_SIGC_CUSCO_Sprint5.xlsx`](lab08/burndown/Burndown_SIGC_CUSCO_Sprint5.xlsx).
3. **Parte 3 — Análisis:**
   * Comparación ideal vs. real por fases (arranque, desviación crítica D4–D7 y recuperación).
   * Desviaciones con causa raíz: re-estimación de `SC-35` (+3 SP, firma digital) y bloqueo de `SC-32` (lector de DNI de la OTI MDSJ). Desviación máxima de +11 SP; se corrigió con *swarming*.
   * Velocidad: Sprint 4 = 8 SP (9.3 %); Sprint 5 = 28 SP (93.3 % del compromiso). Recomendación para el Sprint 6: comprometer como máximo 28 SP.
4. **Trabajo Extra — Actualización diaria del gráfico:**
   * Protocolo diario (Jira al día antes del Daily, lectura del Burndown y regla de alerta del 20 %).
   * Script [`lab08/scripts/actualizar_burndown.py`](lab08/scripts/actualizar_burndown.py): lee el sprint desde la API de Jira, excluye los padres `dividida`, guarda el corte del día en CSV y redibuja el gráfico.
5. **Informe Técnico Final en LaTeX:**
   * Código fuente modular en [`lab08/latex/`](lab08/latex/).
   * Documento compilado con formato oficial de la UNSAAC: [`lab08/INFORME_LABORATORIO_08.pdf`](lab08/INFORME_LABORATORIO_08.pdf).

```bash
# Regenerar figuras y Excel desde los CSV
cd lab08
python scripts/generar_graficos.py
python scripts/crear_excel.py

# Actualización diaria desde Jira (Trabajo extra)
export JIRA_EMAIL="usuario@unsaac.edu.pe"
export JIRA_API_TOKEN="<token personal>"
python scripts/actualizar_burndown.py --sprint <id_sprint>

# Compilar el informe
cd latex && pdflatex -interaction=nonstopmode main.tex && pdflatex -interaction=nonstopmode main.tex
```

---

## 🧹 Contenido del Laboratorio 12 (Refactorización y Buenas Prácticas de Codificación)

1. **Herramientas de Inspección Estática y Calidad (`lab12/herramientas/`):**
   * Configuración formal de **SonarQube** ([`lab12/herramientas/sonar-project.properties`](lab12/herramientas/sonar-project.properties), `unsaac-mdsj-sigc-cusco`) y **ESLint v9.39.5 Flat Config** ([`lab12/herramientas/eslint.config.mjs`](lab12/herramientas/eslint.config.mjs)) articuladas con **Vite+ Check (`oxfmt` / `oxlint` / `tsgolint`)**, **`vue-tsc --noEmit`**, **Laravel Pint v1.32.1 (PSR-12)** y **PHPStan v2.3.0 / Larastan Nivel 7**.
2. **Parte 1 — Detección de Problemas en la Línea Base (`HEAD c1d7c2ad`):**
   * **Código duplicado (DRY):** `1 662` líneas clonadas (`34.21 %` de las `4 858` LOC en 21 archivos auditados), destacando `Create.vue` (972 L) y `Edit.vue` (975 L) con `83.0 %` de clonación, generador `SIGC-YYYY-NNN` triplicado y lógica QR/portapapeles repetida.
   * **Variables ambiguas y literales mágicos:** `37` identificadores crípticos (`$c1..$c6, $e, $s, $q, str`), `18` IDs/literales mágicos acoplados (`Course::find(1..6)`, `'cancelado'`) y `3` casteos débiles (`as any`).
   * **Funciones y componentes largos:** Vistas monolíticas de `975` LOC, `CertificateService::getCourseModules()` de `149` LOC y `SanitizeAcademicDataCommand::handle()` de `102` LOC (`16` problemas en ESLint, `93` *code smells*, deuda SQALE de `11h 16m`, Rating `C·C·A`, Quality Gate `FAILED`).
3. **Parte 2 — Refactorización Estructural Aplicada (`PAR-01` a `PAR-08`, `lab12/codigo/`):**
   * **Métodos pequeños (SRP):** Extracción de `Curso::generarSiguienteCodigo()`, `EstadoCurso::opciones()`, `ServicioDniPeruDevs::consultarEndpoint()` con *fallback* multi-endpoint y reducción de `obtenerModulosCurso()` de `149` a `61` LOC (`-59.06 %`).
   * **Mejor estructura, DRY y nombres descriptivos:** Unificación en `FormularioCurso.vue` reduciendo `Crear.vue` (`80` L) y `Editar.vue` (`83` L) en **`-91.49 %`** (`-44.94 %` en el subsistema), `readonly class PersonaDni`, *Backed Enums*, `usarModalCredencial.ts`, `clipboard.ts` y caída global de duplicación de **`34.21 %` a `2.36 %` (`-94.28 %`)**.
   * **Comentarios útiles e invariantes:** Documentación PHPDoc/TSDoc enfocada en Ley N.° 29733, verificación HMAC-SHA-256 en tiempo constante (`hash_equals`) y *array shapes* verificados en Nivel 7, bajando la deuda técnica SQALE en **`-69.08 %`** (`3h 29m`, Rating **`A·A·A`**, Quality Gate **`PASSED`**).
4. **Parte 3 — Validación mediante Re-ejecución de Pruebas (`lab12/evidencias/`):**
   * **100 % de aprobación (`46/46` pruebas automatizadas, `0` regresiones):** **Pest PHP v4.7.8** (`7` suites, `40 passed`, `125 assertions` en `5.34 s`) y **Vitest v4.1.11** (`3` suites, `6 passed` en `656 ms`).
5. **Trabajo Extra — Aplicación Automatizada de Estándares de Codificación:**
   * Conformidad total (`0` infracciones) verificada en **ESLint v9.39.5** (`16 → 0` problemas), **Vite+ Check** (`126` archivos formateados y `115` auditados), **`vue-tsc --noEmit`** (`0` errores), **Laravel Pint PSR-12** (`82` archivos PHP `passed`) y **PHPStan Nivel 7** (`[OK] No errors`) integrados en `composer ci:check`.
6. **Informe Técnico Final en LaTeX (17 páginas):**
   * Código fuente modular en [`lab12/latex/`](lab12/latex/) y documento compilado sin advertencias en [`lab12/INFORME_LABORATORIO_12.pdf`](lab12/INFORME_LABORATORIO_12.pdf).

```bash
# Reproducir métricas, capturas, compilación LaTeX (0 warnings) y auditoría QA
cd lab12
python scripts/analizar_metricas_lab12.py
python scripts/generar_capturas_lab12.py
python scripts/generar_graficos_lab12.py
python scripts/compilar_informe.py
python scripts/verificar_entregables.py
```

---

## 🔄 Flujo Operativo del Sistema (SIGC-CUSCO)

```text
[INSTITUCIÓN (Municipalidad / DIRCETUR / Empresa)]
   │
   ▼
[Creación del Curso y Asignación Docente (Capacidad, Horas, Fechas)]
   │
   ▼
[Inscripción Digital con Validación de Identidad por DNI]
   │
   ▼
[Control de Asistencia Digital con Token QR Dinámico]
   │
   ▼
[Registro de Notas y Cierre Formal de Acta Académica]
   │
   ▼
[Emisión Masiva de Certificados Digitales con Hash Criptográfico SHA-256]
   │
   ▼
[Verificación Pública con QR/Código + Analítica de Reportes]
```
