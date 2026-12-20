# Laboratorio 11 · Burndown Chart · SIGC-CUSCO / MDSJ

Seguimiento ágil de nuestro **SC Sprint 6** (`30/11/2026` – `11/12/2026`, con corte real verificado el `07/12/2026`) en el proyecto **Sistema Integral de Gestión de Capacitaciones (SIGC-CUSCO)** para la Municipalidad Distrital de San Jerónimo (MDSJ). Incluye el ejemplo base de la guía, el *Burndown Chart* real en Microsoft Excel, el análisis de desviaciones, la evolución de velocidad de los Sprints 4 a 6 y un script para actualizar el gráfico a diario.

## Resumen de datos verificados (corte 07/12/2026)

- **Compromiso inicial y cambio de alcance:** `27 SP` ($\leq 28$ SP recomendados en el Lab 08) + `5 SP` agregados en el Día 3 (`SC-16`, `CourseForm.vue`) = **`32 SP`** en 8 historias.
- **Avance real al Día 6:** **`22 SP`** completados en `ramaFRANKI` (6/8 historias) y **`10 SP`** pendientes (`SC-44`, `SC-16`) en copia local; desviación **`-0.8 SP`** (*En ritmo*).
- **Velocidad histórica real:** Sprint 4 en Jira (`8/86 SP`, `9.3 %`), Sprint 5 real integrado en `main` (`31 SP` mediante PR #3 y PR #4), Sprint 6 al corte del Día 6 (`22 SP` reales / `32 SP` proyectados).
- **Verificación técnica de SIGC-CUSCO:** `292` pruebas aprobadas (`221 Pest` + `71 Vitest`), PHPStan nivel 7 sin alertas, `151` archivos PHP sin errores de sintaxis y `0` errores HTTP `5xx` en el servidor local (puerto `8000`).

## Entregables principales

- `excel/Burndown_SIGC_CUSCO_Sprint6.xlsx`: libro de Microsoft Excel con 5 hojas (`Instrucciones`, `Ejemplo Guia`, `Backlog Sprint 6`, `Burndown Sprint 6`, `Historico Sprints`), **211 fórmulas dinámicas** verificadas en Microsoft Excel sin errores de recálculo, semáforo de desviación (umbral `20 %` = `5.4 SP`) y 4 gráficos nativos.
- `latex/main.pdf`: informe técnico completo del Laboratorio 11.

## Estructura del repositorio

- `scripts/datos_lab11.py`: centraliza los datos del sprint, historias, commits y proyecciones para que el Excel, los gráficos y las tablas del informe coincidan.
- `scripts/crear_excel_burndown.py`: genera `excel/Burndown_SIGC_CUSCO_Sprint6.xlsx` (`xlsxwriter`).
- `scripts/probar_excel.ps1`: abre el libro en Microsoft Excel, recalcula fórmulas, valida 0 errores, exporta `img/fig6_excel_burndown_real.png` y guarda `excel/validacion_excel.json`.
- `scripts/generar_graficos_lab11.py`: genera las 6 figuras analíticas (`img/fig1_*.png` a `img/fig5_*.png`, `img/fig7_*.png`).
- `scripts/actualizar_burndown.py`: script CLI para la actualización diaria tras el *Daily Scrum* (`--mostrar`, `--dia`, `--clave`, `--cambio-alcance`, `--nota`, `--dry-run`).
- `scripts/compilar_informe.py`: compila `latex/main.tex` verificando que no queden advertencias (`Overfull`, `undefined`, `duplicate ignored`, `Negative labelwidth`).
- `scripts/verificar_entregables.py`: comprueba datos, libro Excel, imágenes y PDF final.
- `latex/`: fuentes LaTeX (`config/packages.tex`, `main.tex`, `secciones/00..06`).
- `img/`: escudo de la UNSAAC y las 7 figuras del informe.

## Cómo regenerar y verificar los archivos

```powershell
# 1. Validar los datos centralizados del sprint
python scripts/datos_lab11.py

# 2. Generar el libro Excel, verificar fórmulas y exportar fig6
python scripts/crear_excel_burndown.py
powershell -ExecutionPolicy Bypass -File scripts/probar_excel.ps1

# 3. Generar las 6 gráficas analíticas
python scripts/generar_graficos_lab11.py

# 4. Compilar el informe PDF sin warnings
python scripts/compilar_informe.py

# 5. Ejecutar la revisión completa de entregables
python scripts/verificar_entregables.py
```

## Integrantes

- **Choquenaira Quispe, Noe Franklin** (`133962`)
- **Yaranga Achahui, Aldo** (`103179`)
- **Ccama Enriquez, Carolay** (`210921`)
