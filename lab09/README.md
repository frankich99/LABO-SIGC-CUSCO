# Laboratorio 09 · SIGC-CUSCO / MDSJ

Gestión de riesgos del Sistema Integral de Gestión de Capacitaciones para la
Municipalidad Distrital de San Jerónimo. Corte: **23 de noviembre de 2026**.

## Entrega

- `latex/main.pdf`: único informe PDF.
- `matriz/Matriz_de_Riesgos_SIGC_CUSCO.xlsx`: matriz editable, plan y resumen.

**Solo se entregan esos dos archivos.** La guía original se conserva como requisito;
no es otro informe. Las carpetas de fuentes e imágenes son material de edición.

El Excel contiene seis hojas: Resumen, Escalas, Matriz, Seguimiento, Impactos e
Indicadores. La versión de entrega guarda valores calculados, sin fórmulas en las
celdas, para evitar errores de compatibilidad en visores. No recalcula automáticamente.
Las notas de los riesgos conservan la justificación y las fuentes de referencia.

## Alcance

22 riesgos, las trece preguntas de impacto y ocho indicadores. Los valores
residuales son objetivos; los beneficios económicos y ambientales aún deben medirse.
Las dos capturas proceden de la consulta del entorno local, sin modificar registros.
No se publican datos de participantes ni se presenta el sello HMAC como firma oficial.

## Regenerar

Entorno utilizado: Python 3.12, XlsxWriter, Matplotlib, NumPy, openpyxl, PyMuPDF
y MiKTeX/pdflatex. Los dos últimos paquetes Python se usan para verificación.

Desde esta carpeta, ejecutar por separado:

```powershell
python scripts/crear_excel_riesgos.py
python scripts/generar_graficos_lab9.py
python scripts/preparar_capturas.py
python scripts/compilar_informe.py
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/probar_excel.ps1
python scripts/preparar_excel_entrega.py
python scripts/verificar_entregables.py
```

También es posible compilar manualmente desde `latex/` (ejecutar dos veces):

```powershell
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

La compilación solo produce `latex/main.pdf`; no se copia fuera de `latex/`.
Editar Excel no actualiza el informe: trasladar cambios a `datos_lab9.py` y regenerar.
Regenerar el libro reemplaza la versión generada; guardar aparte cualquier edición manual.
Las pruebas reales de recálculo se ejecutan con Microsoft Excel y guardan su reporte
en la carpeta temporal de OpenCode, no entre los entregables.
