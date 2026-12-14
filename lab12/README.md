# Laboratorio 12 · Refactorización y Buenas Prácticas de Codificación · SIGC-CUSCO / MDSJ

Auditoría estática, detección de *code smells*, refactorización incremental de 8 subsistemas críticos (`PAR-01` a `PAR-08`), verificación de no regresión y aplicación automatizada de estándares de codificación Full-Stack en el proyecto **Sistema Integrado de Gestión de Capacitaciones (SIGC-CUSCO)** para la Municipalidad Distrital de San Jerónimo (MDSJ - Cusco). Contrasta de forma determinista la línea base **`git HEAD c1d7c2ad`** (*Antes*, 21 archivos) frente al árbol refactorizado **`Working Tree 2026-12-14`** (*Después*, 24 archivos).

## Síntesis cuantitativa verificada (Antes vs. Después)

| Métrica / Indicador de calidad | Antes (`HEAD c1d7c2ad`) | Después (`2026-12-14`) | Variación ($\Delta$) |
| :--- | :---: | :---: | :---: |
| **Archivos en la muestra auditada** | `21` (`14` PHP, `7` TS/Vue) | `24` (`14` PHP, `10` TS/Vue) | `+3` (`+14.29 %`) |
| **Líneas físicas totales (LOC)** | `4 858` | `4 026` | **`-832` (`-17.13 %`)** |
| **Líneas netas de código (SLOC)** | `3 925` | `3 236` | **`-689` (`-17.55 %`)** |
| **Líneas duplicadas (% sobre LOC)** | `1 662` (`34.21 %`) | `95` (`2.36 %`) | **`-1 567` (`-94.28 %`)** |
| **Tamaño máx. de página Vue (`pages/`)** | `975 LOC` (`Edit.vue`) | `83 LOC` (`Editar.vue`) | **`-892` (`-91.49 %`)** |
| **Variables ambiguas detectadas** | `37` | `0` | **`-37` (`-100.00 %`)** |
| **Casteos débiles (`as any` / unión)** | `3` | `0` | **`-3` (`-100.00 %`)** |
| **Literales e IDs mágicos** | `18` | `1` | **`-17` (`-94.44 %`)** |
| **Violaciones ESLint v9.39.5** | `16` (`4` errors, `12` warnings) | `0` (`0` errors, `0` warnings) | **`-16` (`-100.00 %`)** |
| ***Code Smells* / *Bugs* (SonarQube)** | `93` smells / `3` bugs | `15` smells / `0` bugs | **`-83.87 %` / `-100 %`** |
| **Deuda técnica SQALE (tiempo / ratio)** | `676 min` (`11h 16m` · `12.76 %`) | `209 min` (`3h 29m` · `4.78 %`) | **`-467 min` (`-69.08 %`)** |
| **Ratings SonarQube (Mant. · Fiab. · Seg.)** | `C · C · A` | **`A · A · A`** | **Triple `A`** |
| **Estado del *Quality Gate*** | `FAILED` | **`PASSED`** | **Aprobado** |
| **Pruebas de no regresión (Pest + Vitest)** | — | **`46 / 46` (`100 %`)** | `40` Pest (`125` asserts) + `6` Vitest |
| **Estándares Full-Stack (Trabajo Extra)** | — | **`0` infracciones** | Pint (`82` PHP), PHPStan L7, `vp check` (`126` arch.), `vue-tsc` |

## Entregables principales

- `latex/main.pdf`: informe técnico completo del Laboratorio 12 compilado sin advertencias tipográficas.
- `codigo/antes/` (`21` archivos, `4 858` LOC) y `codigo/despues/` (`24` archivos, `4 026` LOC): instantáneas completas del código fuente original y refactorizado junto con su manifiesto trazable `codigo/inventario_pares.json` (`PAR-01`..`PAR-08`).
- `herramientas/eslint.config.mjs` y `herramientas/sonar-project.properties`: configuraciones reproducibles de ESLint v9.39.5 (*Flat Config*) y SonarQube (`unsaac-mdsj-sigc-cusco`).
- `evidencias/`: salidas verificables de ESLint Antes/Después, Vite+ (`oxfmt`/`oxlint`), `vue-tsc`, Laravel Pint (PSR-12), PHPStan/Larastan Nivel 7, Pest PHP v4.7.8, Vitest v4.1.11 y métricas AST (`metricas_antes_despues.json`).

## Estructura del repositorio

- `codigo/`: pares de código fuente `antes/`, `despues/` e `inventario_pares.json`.
- `herramientas/`: configuración local de ESLint v9 (`eslint.config.mjs`, `package.json`) y descriptor SonarQube (`sonar-project.properties`).
- `evidencias/`: bitácoras de ejecución estática, pruebas automatizadas y métricas consolidadas en JSON.
- `img/`: escudo institucional de la UNSAAC (`escudo.png`) y las 7 figuras del informe (`fig1_eslint_antes.png` a `fig7_comparativa_metricas.png`).
- `latex/`: fuentes LaTeX (`config/packages.tex`, `main.tex` y `secciones/00..06`).
- `scripts/analizar_metricas_lab12.py`: motor AST/CPD que analiza `codigo/antes` vs. `codigo/despues` y regenera `evidencias/metricas_antes_despues.json` y `scripts/datos_lab12.py`.
- `scripts/datos_lab12.py`: fuente única de verdad verificada para tablas, gráficos e invariantes del informe.
- `scripts/generar_capturas_lab12.py` y `scripts/generar_graficos_lab12.py`: generan las capturas de evidencia (`fig1`..`fig6`) y el panel comparativo (`fig7`).
- `scripts/compilar_informe.py`: compila `latex/main.tex` verificando `0` advertencias (`Overfull`, `undefined`, `duplicate ignored`, `Negative labelwidth`).
- `scripts/verificar_entregables.py`: auditoría automatizada integral de datos, código extraído, configuraciones, evidencias, figuras e informe PDF (`--render` exporta vistas previas PNG a 150 DPI).

## Cómo regenerar y verificar los entregables

```powershell
# 1. Recalcular métricas AST/CPD y validar invariantes de datos_lab12.py
python scripts/analizar_metricas_lab12.py
python scripts/datos_lab12.py

# 2. Regenerar capturas de herramientas (fig1..fig6) y panel comparativo (fig7)
python scripts/generar_capturas_lab12.py
python scripts/generar_graficos_lab12.py

# 3. Compilar el informe LaTeX a PDF verificando cero warnings de maquetación
python scripts/compilar_informe.py

# 4. Ejecutar la auditoría integral de entregables (añadir --render para QA visual)
python scripts/verificar_entregables.py --render
```

## Integrantes

- **Choquenaira Quispe, Noe Franklin** (`133962`)
- **Yaranga Achahui, Aldo** (`103179`)
- **Ccama Enriquez, Carolay** (`210921`)
