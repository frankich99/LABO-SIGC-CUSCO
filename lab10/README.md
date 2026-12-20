# Laboratorio 10 · SIGC-CUSCO / MDSJ

Implementación de pruebas unitarias, pruebas funcionales y flujo TDD (Red--Green--Refactor) sobre el sistema real `SIGC-CUSCO`.

## Entregables

- `latex/main.pdf`: informe técnico del Laboratorio 10 con las evidencias de ejecución e interacción.
- Código fuente y pruebas integradas en `F:\unsaac\Ing de Software\SIGC-CUSCO`:
  - `app/Services/CourseScheduleService.php`
  - `app/Http/Controllers/CourseScheduleController.php`
  - `resources/js/pages/schedules/Index.vue`
  - `tests/Unit/Services/CourseScheduleServiceTest.php`
  - `tests/Unit/Services/AttendanceDniExtractorTest.php`
  - `tests/Feature/CourseScheduleTest.php`
  - `tests/Feature/Auth/AuthenticationTest.php`
  - `tests/Feature/Auth/RegistrationTest.php`

## Regenerar

```powershell
python scripts/generar_capturas_terminal.py
python scripts/compilar_informe.py
```
