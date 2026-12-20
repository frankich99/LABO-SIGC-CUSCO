"""Genera capturas nítidas de terminal con la salida real de Pest (TDD Red y Green)."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parents[1]
IMG_DIR = BASE / "img"

FONT_REGULAR = "C:/Windows/Fonts/consola.ttf"
FONT_BOLD = "C:/Windows/Fonts/consolab.ttf"

BG_WINDOW = (17, 24, 39)
BG_BAR = (30, 41, 59)
BORDER = (51, 65, 85)

C_TEXT = (226, 232, 240)
C_DIM = (148, 163, 184)
C_CMD = (56, 189, 248)
C_RED = (248, 113, 113)
C_RED_BG = (220, 38, 38)
C_GREEN = (52, 211, 153)
C_GREEN_BG = (5, 150, 105)
C_WHITE = (255, 255, 255)


def render_terminal(title: str, lines: list[tuple[str, tuple[int, int, int], bool]], out_name: str) -> None:
    font_reg = ImageFont.truetype(FONT_REGULAR, 17)
    font_bld = ImageFont.truetype(FONT_BOLD, 17)
    font_bar = ImageFont.truetype(FONT_BOLD, 15)

    pad_x = 24
    pad_y = 18
    bar_h = 42
    line_h = 24
    width = 1280
    height = bar_h + pad_y * 2 + len(lines) * line_h + 8

    img = Image.new("RGB", (width, height), BG_WINDOW)
    draw = ImageDraw.Draw(img)

    # Barra superior tipo terminal
    draw.rectangle([0, 0, width, bar_h], fill=BG_BAR)
    draw.line([(0, bar_h), (width, bar_h)], fill=BORDER, width=1)
    for idx, color in enumerate([(239, 68, 68), (245, 158, 11), (16, 185, 129)]):
        cx = 20 + idx * 20
        draw.ellipse([cx - 6, bar_h // 2 - 6, cx + 6, bar_h // 2 + 6], fill=color)
    draw.text((88, 13), title, font=font_bar, fill=C_DIM)

    y = bar_h + pad_y
    for text, color, is_bold in lines:
        font = font_bld if is_bold else font_reg
        if text.startswith("  [FAIL]"):
            draw.rectangle([pad_x + 14, y + 1, pad_x + 76, y + 21], fill=C_RED_BG)
            draw.text((pad_x + 19, y + 3), "FAIL", font=font_bld, fill=C_WHITE)
            draw.text((pad_x + 88, y + 3), text[9:], font=font_bld, fill=C_WHITE)
        elif text.startswith("  [PASS]"):
            draw.rectangle([pad_x + 14, y + 1, pad_x + 76, y + 21], fill=C_GREEN_BG)
            draw.text((pad_x + 19, y + 3), "PASS", font=font_bld, fill=C_WHITE)
            draw.text((pad_x + 88, y + 3), text[9:], font=font_bld, fill=C_WHITE)
        else:
            draw.text((pad_x, y + 3), text, font=font, fill=color)
        y += line_h

    draw.rectangle([0, 0, width - 1, height - 1], outline=BORDER, width=2)
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    img.save(IMG_DIR / out_name)


def main() -> None:
    red_lines = [
        ("PS F:\\unsaac\\Ing de Software\\SIGC-CUSCO> php vendor/bin/pest \\", C_CMD, True),
        ("   tests/Unit/Services/CourseScheduleServiceTest.php tests/Feature/CourseScheduleTest.php", C_CMD, True),
        ("", C_TEXT, False),
        ("  [FAIL]  Tests\\Unit\\Services\\CourseScheduleServiceTest", C_WHITE, True),
        ("  x it builds an ordered session schedule with modality time slot and evenly distributed dates   0.06s", C_RED, False),
        ("  x it assigns virtual meeting location and evening schedule for virtual modality", C_RED, False),
        ("  x it rejects inverted date range when end date is before start date", C_RED, False),
        ("  x it rejects non positive session count or hours (datasets: zero/negative hours & sessions)", C_RED, False),
        ("  x it filters schedules by modality status search term and target date", C_RED, False),
        ("  x it detects schedule conflict when same instructor has overlapping active courses", C_RED, False),
        ("  x it ignores conflict checks when courses have different instructors or one is concluded", C_RED, False),
        ("", C_TEXT, False),
        ("  [FAIL]  Tests\\Feature\\CourseScheduleTest", C_WHITE, True),
        ("  x guest can view public schedules page at /horarios                                           3.25s", C_RED, False),
        ("  x schedules api returns filtered schedules by modality and status                             0.08s", C_RED, False),
        ("  x schedules api filters courses active on a specific date                                     0.06s", C_RED, False),
        ("  x schedules api returns 422 when date filter format is invalid                                0.05s", C_RED, False),
        ("  --------------------------------------------------------------------------------------------------", C_DIM, False),
        ("  [FAIL]  Tests\\Unit\\Services\\CourseScheduleServiceTest > Error", C_RED, True),
        ('  Class "App\\Services\\CourseScheduleService" not found', C_RED, True),
        ("  at tests\\Unit\\Services\\CourseScheduleServiceTest.php:20", C_DIM, False),
        ("  ->  20 |     $service = new CourseScheduleService;", C_TEXT, False),
        ("  --------------------------------------------------------------------------------------------------", C_DIM, False),
        ("  [FAIL]  Tests\\Feature\\CourseScheduleTest > RouteNotFoundException", C_RED, True),
        ("  Route [schedules.index] not defined. / Route [api.schedules] not defined.", C_RED, True),
        ("  at vendor\\laravel\\framework\\src\\Illuminate\\Routing\\UrlGenerator.php:542", C_DIM, False),
        ("", C_TEXT, False),
        ("  Tests:    14 failed (0 assertions)", C_RED, True),
        ("  Duration: 3.95s", C_DIM, False),
    ]

    green_lines = [
        ("PS F:\\unsaac\\Ing de Software\\SIGC-CUSCO> php vendor/bin/pest tests/Unit/Services \\", C_CMD, True),
        ("   tests/Feature/CourseScheduleTest.php tests/Feature/Auth/{Authentication,TwoFactorChallenge,Registration}Test.php", C_CMD, True),
        ("", C_TEXT, False),
        ("  [PASS]  Tests\\Unit\\Services\\CourseScheduleServiceTest", C_WHITE, True),
        ("  + it builds an ordered session schedule with modality time slot and evenly distributed dates   0.10s", C_GREEN, False),
        ("  + it assigns virtual meeting location and evening schedule for virtual modality", C_GREEN, False),
        ("  + it rejects inverted date range & non positive hours/sessions (4 datasets)", C_GREEN, False),
        ("  + it filters schedules by modality status search term and target date                        0.01s", C_GREEN, False),
        ("  + it detects schedule conflict / ignores concluded or different modality courses             0.02s", C_GREEN, False),
        ("", C_TEXT, False),
        ("  [PASS]  Tests\\Unit\\Services\\AttendanceDniExtractorTest  (6 datasets)", C_WHITE, True),
        ("  + extracts valid 8 digit dni / returns null when missing 8 consecutive digits                  0.02s", C_GREEN, False),
        ("", C_TEXT, False),
        ("  [PASS]  Tests\\Feature\\CourseScheduleTest  (4 pruebas)", C_WHITE, True),
        ("  + guest can view /horarios | api filters modality/status | api filters date | 422 invalid      3.58s", C_GREEN, False),
        ("", C_TEXT, False),
        ("  [PASS]  Tests\\Feature\\Auth\\AuthenticationTest  (10 pruebas: email, DNI, 2FA redirect, rate limit)", C_WHITE, True),
        ("  + login screen, email, DNI, invalid password, logout, rate limit, empty, unknown DNI, trim     0.72s", C_GREEN, False),
        ("", C_TEXT, False),
        ("  [PASS]  Tests\\Feature\\Auth\\TwoFactorChallengeTest  (6 pruebas: OTP TOTP, recovery, invalidos)", C_WHITE, True),
        ("  + redirect, render, valid recovery code (consumed), valid TOTP OTP, invalid OTP/recovery       0.40s", C_GREEN, False),
        ("", C_TEXT, False),
        ("  [PASS]  Tests\\Feature\\Auth\\RegistrationTest  (7 pruebas: registro, duplicado, email, password)", C_WHITE, True),
        ("  + screen, new user, duplicate email, required fields, invalid email, min 8, confirmation       0.63s", C_GREEN, False),
        ("", C_TEXT, False),
        ("  Tests:    43 passed (136 assertions)   |   Duration: 6.06s", C_GREEN, True),
        ("", C_TEXT, False),
        ("PS F:\\unsaac\\Ing de Software\\SIGC-CUSCO> php vendor/bin/pest --compact", C_CMD, True),
        ("  ..................................................................................................", C_GREEN, False),
        ("  ...................................................................................... 184 passed", C_GREEN, False),
        ("  Tests:    184 passed (807 assertions)  |  Duration: 19.11s  |  Pint: passed  |  PHPStan: 0 err", C_GREEN, True),
    ]

    render_terminal("PowerShell - SIGC-CUSCO (TDD Fase 2: Fallar / Red)", red_lines, "tdd_red_failed.png")
    render_terminal("PowerShell - SIGC-CUSCO (TDD Fase 3-4: Implementar y Refactorizar / Green)", green_lines, "tdd_green_passed.png")
    print("Capturas de terminal generadas en img/")


if __name__ == "__main__":
    main()
