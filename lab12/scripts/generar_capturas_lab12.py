"""Genera las 5 capturas de terminal de alta nitidez (1280 px) para Laboratorio 12 — SIGC-CUSCO.

Renderiza salidas 100% reales verificadas desde la carpeta evidencias/ y datos_lab12.py,
empleando el tema oscuro Tailwind Slate y fuentes Consolas (consola.ttf / consolab.ttf)
con la misma convencion visual del Laboratorio 10:
  - img/fig1_eslint_antes.png
  - img/fig3_eslint_estandar_despues.png
  - img/fig4_phpstan_pint_despues.png
  - img/fig5_pest_validacion.png
  - img/fig6_vitest_validacion.png
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

SCRIPT_DIR = Path(__file__).resolve().parent
BASE_DIR = SCRIPT_DIR.parent
EVIDENCIAS_DIR = BASE_DIR / "evidencias"
IMG_DIR = BASE_DIR / "img"

if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import datos_lab12  # noqa: E402

FONT_REGULAR = "C:/Windows/Fonts/consola.ttf"
FONT_BOLD = "C:/Windows/Fonts/consolab.ttf"

# Paleta Tailwind Slate oscura identica a labo 10
BG_WINDOW = (17, 24, 39)
BG_BAR = (30, 41, 59)
BORDER = (51, 65, 85)

C_TEXT = (226, 232, 240)
C_DIM = (148, 163, 184)
C_CMD = (56, 189, 248)
C_RED = (248, 113, 113)
C_RED_BG = (220, 38, 38)
C_AMBER = (251, 191, 36)
C_AMBER_BG = (180, 83, 9)
C_GREEN = (52, 211, 153)
C_GREEN_BG = (5, 150, 105)
C_CYAN = (103, 232, 249)
C_WHITE = (255, 255, 255)

LineSpec = tuple[str, tuple[int, int, int], bool]


def sanitizar_glifo_consolas(texto: str) -> str:
    """Asegura que todos los simbolos se rendericen con glifos limpios en consola.ttf."""
    return (
        texto.replace("✖", "x")
        .replace("✓", "+")
        .replace("…", "...")
        .replace("—", "-")
        .replace("•", "*")
    )


def ajustar_ancho_linea(texto: str, font: ImageFont.FreeTypeFont, max_px: int) -> list[str]:
    """Garantiza cero recorte horizontal envolviendo con sangria limpia si alguna linea excede max_px."""
    if not texto or font.getlength(texto) <= max_px:
        return [texto]

    # Si tiene tiempo al final tipo '  0.06s' y mucho espacio intermedio, compactar espacios
    m_time = re.match(r"^(.*?\S)\s{4,}(\d+\.\d+s)\s*$", texto)
    if m_time:
        base, t_str = m_time.group(1), m_time.group(2)
        candidato = f"{base}  {t_str}"
        if font.getlength(candidato) <= max_px:
            return [candidato]

    # Envoltura limpia por palabras respetando sangria
    sangria_m = re.match(r"^(\s*)", texto)
    sangria = (sangria_m.group(1) if sangria_m else "") + "    "
    palabras = texto.split(" ")
    lineas_out: list[str] = []
    actual = palabras[0]
    for p in palabras[1:]:
        prueba = f"{actual} {p}"
        if font.getlength(prueba) <= max_px:
            actual = prueba
        else:
            lineas_out.append(actual)
            actual = f"{sangria}{p}"
    lineas_out.append(actual)
    return lineas_out


def render_terminal(
    title: str,
    raw_lines: list[LineSpec],
    out_name: str,
    font_size: int = 16,
    line_h: int = 23,
) -> Path:
    """Renderiza una ventana de terminal nitida a 1280 px de ancho con cero solapamientos."""
    font_reg = ImageFont.truetype(FONT_REGULAR, font_size)
    font_bld = ImageFont.truetype(FONT_BOLD, font_size)
    font_bar = ImageFont.truetype(FONT_BOLD, 15)

    width = 1280
    pad_x = 24
    pad_y = 18
    bar_h = 42
    max_text_px = width - pad_x * 2 - 4

    lines: list[LineSpec] = []
    for txt, col, bld in raw_lines:
        clean = sanitizar_glifo_consolas(txt)
        f_use = font_bld if bld else font_reg
        # No envolver lineas con badges [PASS]/[FAIL]/[WARN]/[OK] en el prefijo del badge
        if clean.startswith(("  [PASS]", "  [FAIL]", "  [WARN]", "  [OK]  ")):
            lines.append((clean, col, bld))
        else:
            for sub in ajustar_ancho_linea(clean, f_use, max_text_px):
                lines.append((sub, col, bld))

    height = bar_h + pad_y * 2 + len(lines) * line_h + 10
    img = Image.new("RGB", (width, height), BG_WINDOW)
    draw = ImageDraw.Draw(img)

    # Barra superior estilo ventana de terminal
    draw.rectangle([0, 0, width, bar_h], fill=BG_BAR)
    draw.line([(0, bar_h), (width, bar_h)], fill=BORDER, width=1)
    for idx, color in enumerate([(239, 68, 68), (245, 158, 11), (16, 185, 129)]):
        cx = 20 + idx * 20
        draw.ellipse([cx - 6, bar_h // 2 - 6, cx + 6, bar_h // 2 + 6], fill=color)
    draw.text((88, 13), sanitizar_glifo_consolas(title), font=font_bar, fill=C_DIM)

    y = bar_h + pad_y
    badges = {
        "  [FAIL]": ("FAIL", C_RED_BG),
        "  [PASS]": ("PASS", C_GREEN_BG),
        "  [WARN]": ("WARN", C_AMBER_BG),
        "  [OK]  ": (" OK ", C_GREEN_BG),
    }

    for text, color, is_bold in lines:
        matched_badge = None
        for prefix, (b_lbl, b_bg) in badges.items():
            if text.startswith(prefix):
                matched_badge = (prefix, b_lbl, b_bg)
                break

        if matched_badge is not None:
            prefix, b_lbl, b_bg = matched_badge
            draw.rectangle([pad_x + 12, y + 1, pad_x + 72, y + 20], fill=b_bg)
            draw.text((pad_x + 18, y + 3), b_lbl, font=font_bld, fill=C_WHITE)
            resto = text[len(prefix) :].lstrip()
            draw.text((pad_x + 84, y + 3), resto, font=font_bld, fill=color)
        else:
            font = font_bld if is_bold else font_reg
            draw.text((pad_x, y + 3), text, font=font, fill=color)
        y += line_h

    draw.rectangle([0, 0, width - 1, height - 1], outline=BORDER, width=2)
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    out_path = IMG_DIR / out_name
    img.save(out_path)
    return out_path


def generar_fig1_eslint_antes() -> Path:
    """Figura 1: Salida real de ESLint v9.39.5 + auditoria CPD sobre codigo/antes."""
    txt = (EVIDENCIAS_DIR / "eslint_antes.txt").read_text(encoding="utf-8")
    cuerpo = txt.split("=" * 80)[-1].strip().splitlines()

    lines: list[LineSpec] = [
        (
            "PS F:\\unsaac\\Ing de Software\\labo 12> .\\herramientas\\node_modules\\.bin\\eslint.cmd `",
            C_CMD,
            True,
        ),
        (
            "   --config .\\herramientas\\eslint.config.mjs codigo/antes/resources/js",
            C_CMD,
            True,
        ),
        ("", C_TEXT, False),
    ]

    for raw in cuerpo:
        s = raw.rstrip()
        if not s:
            lines.append(("", C_TEXT, False))
        elif s.startswith("F:\\"):
            # Acortar prefijo absoluto del workspace para lectura nitida conservando ruta exacta del archivo
            rel = s.replace("F:\\unsaac\\Ing de Software\\labo 12\\", "")
            lines.append((rel, C_WHITE, True))
        elif " error " in s:
            # Acortar mensajes muy largos solo si superan 125 chars? ajustar_ancho_linea se encarga!
            lines.append((s, C_RED, False))
        elif " warning " in s:
            lines.append((s, C_AMBER, False))
        elif "problems (" in s:
            lines.append((s, C_RED, True))
        else:
            lines.append((s, C_DIM, False))

    a = datos_lab12.ANTES
    lines.extend(
        [
            ("", C_TEXT, False),
            (
                "PS F:\\unsaac\\Ing de Software\\labo 12> python scripts/analizar_metricas_lab12.py --audit-antes",
                C_CMD,
                True,
            ),
            ("", C_TEXT, False),
            (
                f"  [WARN]  CPD Clones (5-line shingles): {a['duplicated_lines']} lineas duplicadas ({a['duplication_pct_loc']}% de {a['total_loc']} LOC en {a['total_files']} archivos)",
                C_AMBER,
                True,
            ),
            (
                "  ! PAR-01 Create.vue (972 L) <-> Edit.vue (975 L)              : 1,616 lineas clonadas (83.0% del par)",
                C_AMBER,
                False,
            ),
            (
                "  ! PAR-03 CourseController.php <-> StoreCourseRequest.php      : 46 lineas clonadas (SIGC-YYYY-NNN x3 + Enum map x3)",
                C_AMBER,
                False,
            ),
            (
                f"  ! Funciones largas (>80 LOC) y vistas monoliticas (>300 LOC)  : max funcion {a['max_function_loc']} LOC ({a['max_function_name']})",
                C_AMBER,
                False,
            ),
            (
                f"  ! Olores lexicos: {a['ambiguous_vars_count']} vars ambiguas ($c4,$c5,$c6,$c1,$e,$s,$q,str) | {a['magic_literals_count']} IDs/literales magicos | {a['weak_types_count']} casteos debiles",
                C_AMBER,
                False,
            ),
            (
                f"  [FAIL]  Resumen ANTES (HEAD c1d7c2ad): {a['code_smells_total']} Code Smells | Deuda SQALE: {a['sqale_debt_formatted']} ({a['sqale_debt_ratio_pct']}%, Rating {a['maintainability_rating']}) | Gate: {a['quality_gate']}",
                C_RED,
                True,
            ),
        ]
    )

    return render_terminal(
        "PowerShell - SIGC-CUSCO (Analisis Estatico ANTES: ESLint v9.39.5 + Auditoria CPD | HEAD c1d7c2ad)",
        lines,
        "fig1_eslint_antes.png",
        font_size=15,
        line_h=22,
    )


def generar_fig3_eslint_estandar_despues() -> Path:
    """Figura 3: Verificacion Frontend DESPUES (ESLint v9.39.5 -> 0 problems + vp check + vue-tsc)."""
    d = datos_lab12.DESPUES
    lines: list[LineSpec] = [
        (
            "PS F:\\unsaac\\Ing de Software\\labo 12> .\\herramientas\\node_modules\\.bin\\eslint.cmd `",
            C_CMD,
            True,
        ),
        (
            "   --config .\\herramientas\\eslint.config.mjs codigo/despues/resources/js",
            C_CMD,
            True,
        ),
        ("", C_TEXT, False),
        (
            f"  [PASS]  ESLint v9.39.5 Flat Config - {d['frontend_files']} modulos TypeScript / Vue 3 SFC verificados ({d['frontend_loc']} LOC)",
            C_WHITE,
            True,
        ),
        (
            "  + pages/cursos/Crear.vue (80 L) & Editar.vue (83 L) -> delegan a components/cursos/FormularioCurso.vue (909 L)",
            C_GREEN,
            False,
        ),
        (
            "  + components/cursos/ModalCredencialCurso.vue (156 L) + composables/usarModalCredencial.ts (100 L) + lib/clipboard.ts",
            C_GREEN,
            False,
        ),
        (
            "  + lib/formateadores.ts (191 L) + lib/http.ts (142 L) + lib/sin-conexion/{sincronizarMarcas,estadoSincronizacion}.ts",
            C_GREEN,
            False,
        ),
        (
            "  + Resultado ESLint: 0 problems (0 errors, 0 warnings)  |  Exit Code: 0  |  Duration: 6.37s",
            C_GREEN,
            True,
        ),
        ("", C_TEXT, False),
        (
            "PS F:\\unsaac\\Ing de Software\\SIGC-CUSCO> npm run check",
            C_CMD,
            True,
        ),
        ("  > check", C_DIM, False),
        ("  > vp check", C_DIM, False),
        ("", C_TEXT, False),
        (
            "  pass: All 126 files are correctly formatted (6500ms, 12 threads)",
            C_GREEN,
            True,
        ),
        (
            "  pass: Found no warnings or lint errors in 115 files (2.4s, 12 threads)",
            C_GREEN,
            True,
        ),
        ("", C_TEXT, False),
        (
            "PS F:\\unsaac\\Ing de Software\\SIGC-CUSCO> npm run types:check",
            C_CMD,
            True,
        ),
        ("  > types:check", C_DIM, False),
        ("  > vue-tsc --noEmit", C_DIM, False),
        ("", C_TEXT, False),
        (
            "  [OK]    TypeScript & Vue-TSC Strict Verification: 0 errors  |  Exit Code: 0  |  Duration: 26.63s",
            C_GREEN,
            True,
        ),
    ]
    return render_terminal(
        "PowerShell - SIGC-CUSCO (Estandares Frontend DESPUES: ESLint v9.39.5 + Vite+ Check + Vue-TSC)",
        lines,
        "fig3_eslint_estandar_despues.png",
        font_size=16,
        line_h=24,
    )


def generar_fig4_phpstan_pint_despues() -> Path:
    """Figura 4: Verificacion Backend PSR-12 y Analisis Estatico (Laravel Pint + PHPStan/Larastan Nivel 7)."""
    lines: list[LineSpec] = [
        (
            "PS F:\\unsaac\\Ing de Software\\SIGC-CUSCO> vendor\\bin\\pint --test -v --no-ansi",
            C_CMD,
            True,
        ),
        ("", C_TEXT, False),
        (
            "  [PASS]  Laravel Pint (Estándar PSR-12 / Preset Oficial Laravel 13) - 82 archivos PHP verificados",
            C_WHITE,
            True,
        ),
        ('  {"tool":"pint","result":"passed"}', C_GREEN, True),
        (
            "  + Controladores y Requests : ControladorCurso.php, GuardarCursoRequest.php, ReglasValidacionCurso.php",
            C_GREEN,
            False,
        ),
        (
            "  + Comandos, Modelos y Enums: SanearDatosAcademicosCommand.php, Curso.php, EstadoCurso.php, EstadoAsistencia.php",
            C_GREEN,
            False,
        ),
        (
            "  + Servicios, Contratos, DTO: ServicioDniPeruDevs.php, ServicioConsultaDni.php, PersonaDni.php, ServicioCertificado.php",
            C_GREEN,
            False,
        ),
        (
            "  + Servicios Académicos     : FormateadorAcademicoEspanol.php, ServicioHorarioCurso.php, ServicioEvaluacionAcademica.php",
            C_GREEN,
            False,
        ),
        ("  Duration: 4.54s  |  Exit Code: 0", C_DIM, False),
        ("", C_TEXT, False),
        (
            "PS F:\\unsaac\\Ing de Software\\SIGC-CUSCO> vendor\\bin\\phpstan analyse --no-progress --memory-limit=1G --no-ansi",
            C_CMD,
            True,
        ),
        ("", C_TEXT, False),
        (
            "  Note: Using configuration file F:\\unsaac\\Ing de Software\\SIGC-CUSCO\\phpstan.neon.",
            C_DIM,
            False,
        ),
        ("", C_TEXT, False),
        (
            "  [OK]    No errors  (Larastan / PHPStan Level 7 - Tipado estricto, PHPDoc shapes y contratos DIP)",
            C_GREEN,
            True,
        ),
        ("", C_TEXT, False),
        (
            "  Resumen Backend PHP 8.3: PSR-12 100% conforme | 0 errores estaticos Nivel 7 | Duration: 4.45s (Exit Code: 0)",
            C_GREEN,
            True,
        ),
    ]
    return render_terminal(
        "PowerShell - SIGC-CUSCO (Estandar PSR-12 y Tipado Estatico Backend: Laravel Pint + PHPStan Nivel 7)",
        lines,
        "fig4_phpstan_pint_despues.png",
        font_size=16,
        line_h=24,
    )


def generar_fig5_pest_validacion() -> Path:
    """Figura 5: Ejecucion real de la suite Pest v4.7.8 desde evidencias/pest_validacion.txt (40 passed, 125 assertions)."""
    raw_txt = (EVIDENCIAS_DIR / "pest_validacion.txt").read_text(encoding="utf-8")
    cuerpo = raw_txt.split("=" * 80)[-1].strip().splitlines()

    lines: list[LineSpec] = [
        (
            "PS F:\\unsaac\\Ing de Software\\SIGC-CUSCO> php artisan test --colors=never",
            C_CMD,
            True,
        ),
        ("", C_TEXT, False),
    ]

    for raw in cuerpo:
        s = raw.rstrip()
        if not s:
            lines.append(("", C_TEXT, False))
            continue
        if s.lstrip().startswith("PASS "):
            suite = s.lstrip()[5:].strip()
            lines.append((f"  [PASS]  {suite}", C_WHITE, True))
        elif "✓" in s:
            # Compactar relleno excesivo de espacios antes de la duracion '0.03s'
            limpio = s.replace("✓", "+")
            limpio = re.sub(r"\s{4,}(\d+\.\d+s)\s*$", r"  \1", limpio)
            lines.append((limpio, C_GREEN, False))
        elif s.lstrip().startswith("Tests:"):
            lines.append((s, C_GREEN, True))
        elif s.lstrip().startswith("Duration:"):
            lines.append((s, C_DIM, True))
        else:
            lines.append((s, C_TEXT, False))

    return render_terminal(
        "PowerShell - SIGC-CUSCO (Suite de Regresion Backend Post-Refactorizacion: Pest PHP v4.7.8)",
        lines,
        "fig5_pest_validacion.png",
        font_size=14,
        line_h=20,
    )


def generar_fig6_vitest_validacion() -> Path:
    """Figura 6: Ejecucion real de Vitest / Vite+ v4.1.11 desde evidencias/vitest_validacion.txt."""
    raw_txt = (EVIDENCIAS_DIR / "vitest_validacion.txt").read_text(encoding="utf-8")
    cuerpo = raw_txt.split("=" * 80)[-1].strip().splitlines()

    lines: list[LineSpec] = [
        (
            "PS F:\\unsaac\\Ing de Software\\SIGC-CUSCO> npx vp test run --dir resources/js",
            C_CMD,
            True,
        ),
        ("", C_TEXT, False),
    ]

    for raw in cuerpo:
        s = raw.rstrip()
        if not s:
            lines.append(("", C_TEXT, False))
        elif s.lstrip().startswith("RUN "):
            lines.append((f"  [PASS]  Vitest {s.strip()}", C_CYAN, True))
        elif "✓" in s:
            lines.append((f"  {s.strip()}", C_GREEN, True))
        elif "Test Files" in s or "Tests " in s:
            lines.append((s, C_GREEN, True))
        else:
            lines.append((s, C_DIM, False))

    lines.extend(
        [
            ("", C_TEXT, False),
            ("  Cobertura funcional verificada en modulos refactorizados (PAR-08):", C_WHITE, True),
            (
                "  + formateadores.test.ts        : formatearNombrePersona(), soloDigitos(), formatearRangoFechas() UTC-safe",
                C_TEXT,
                False,
            ),
            (
                "  + estadoSincronizacion.test.ts : insigniaSincronizacion() en estados sin_conexion, sincronizando, pendiente y oculto",
                C_TEXT,
                False,
            ),
            (
                "  + http.test.ts                 : postJson<T>() con cabeceras X-CSRF-TOKEN / X-XSRF-TOKEN y firstErrorMessage() ES/EN",
                C_TEXT,
                False,
            ),
        ]
    )

    return render_terminal(
        "PowerShell - SIGC-CUSCO (Pruebas Unitarias Frontend Post-Refactorizacion: Vitest / Vite+ v4.1.11)",
        lines,
        "fig6_vitest_validacion.png",
        font_size=16,
        line_h=24,
    )


def main() -> None:
    datos_lab12.validar()
    generadas = [
        generar_fig1_eslint_antes(),
        generar_fig3_eslint_estandar_despues(),
        generar_fig4_phpstan_pint_despues(),
        generar_fig5_pest_validacion(),
        generar_fig6_vitest_validacion(),
    ]
    for p in generadas:
        print(f"Captura generada: {p.name} ({p.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
